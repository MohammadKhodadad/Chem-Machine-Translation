from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import textwrap
import time
from collections import Counter
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

from chem_machine_translation.evaluation.metrics import (
    reference_target_terms,
    select_terminology_terms,
)

DEFAULT_PREDICTIONS = (
    Path("runs/jrc_5_anchor_two_models/predictions/gpt_4_1_nano/articles.jsonl"),
    Path("runs/jrc_5_anchor_two_models/predictions/gpt_4_1_mini/articles.jsonl"),
)


def occurrences(text, term):
    return [(match.start(), match.end())
            for match in re.finditer(re.escape(term), text, flags=re.IGNORECASE)]


def collect_candidates(paths):
    candidates = []
    inventory = Counter()
    for path in paths:
        with path.open(encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, 1):
                row = json.loads(line)
                candidate = row.get("predicted_translation", "").strip()
                reference = row.get("ground_truth_translation", "").strip()
                language = row.get("target_language_code") or row.get("target_language")
                inventory[(str(path), str(language))] += 1
                terms = []
                for entry in select_terminology_terms(
                    row.get("metadata", {}).get("terminology", []), term_groups=("refined",),
                ):
                    for term in entry.get("target_terms", []):
                        if occurrences(reference, term) and term.casefold() not in {
                            value.casefold() for value in terms
                        }:
                            terms.append(term)
                if (not candidate or not reference or not terms
                    or candidate == row.get("source_text")):
                    continue
                candidates.append({
                    "prediction_path": path.as_posix(), "prediction_line": line_number,
                    "source_id": row.get("source_id"), "direction": row.get("direction"),
                    "model": row.get("model"), "model_run": row.get("model_run"),
                    "target_language": language, "source": row.get("source_text", ""),
                    "candidate": candidate, "reference": reference, "terms": terms,
                    "exact_terms": sum(bool(occurrences(candidate, term)) for term in terms),
                    "candidate_sha256": hashlib.sha256(candidate.encode("utf-8")).hexdigest(),
                    "reference_sha256": hashlib.sha256(reference.encode("utf-8")).hexdigest(),
                })
    return candidates, [
        {"path": path, "target_language": language, "rows": count}
        for (path, language), count in sorted(inventory.items())
    ]


def select_cases(candidates, count=10):
    selected, identities = [], set()
    languages = sorted({row["target_language"] for row in candidates})
    for round_index in range(count):
        for language in languages:
            eligible = [row for row in candidates if row["target_language"] == language
                        and row["source_id"] not in identities]
            if not eligible:
                continue
            eligible.sort(key=lambda row: (
                (1 if round_index % 2 == 0 else -1) * row["exact_terms"] / len(row["terms"]),
                len(row["candidate"]), row["prediction_path"], row["prediction_line"],
            ))
            chosen = dict(eligible[0], case_id=f"case-{len(selected) + 1:02d}")
            selected.append(chosen)
            identities.add(chosen["source_id"])
            if len(selected) == count:
                return selected
    raise ValueError(f"Only {len(selected)} distinct eligible cases found; requested {count}.")


def build_term_ablation(case, term, replacement):
    if term not in case["terms"] or not occurrences(case["reference"], term):
        raise ValueError("The ablated term must be a refined reference-present term.")
    spans = occurrences(case["candidate"], term)
    if not spans:
        raise ValueError("The intact candidate must contain the selected term.")
    if not replacement.strip() or occurrences(replacement, term):
        raise ValueError("The wrong-term replacement must be nonempty and exclude the key term.")
    variants = []
    for condition, inserted in (("kept", None), ("removed", ""), ("wrong_term", replacement)):
        candidate = case["candidate"]
        if inserted is not None:
            for start, end in reversed(spans):
                candidate = candidate[:start] + inserted + candidate[end:]
        variants.append({
            **case, "case_id": f"{case['case_id']}-{condition}", "condition": condition,
            "original_case_id": case["case_id"], "ablated_term": term,
            "replaced_spans": spans if inserted is not None else [],
            "inserted_text": inserted, "candidate": candidate,
            "candidate_sha256": hashlib.sha256(candidate.encode("utf-8")).hexdigest(),
            "exact_terms": sum(bool(occurrences(candidate, value)) for value in case["terms"]),
        })
    return variants


def term_trace(text, term, offsets, best_scores, best_indices, candidate, candidate_offsets):
    spans = occurrences(text, term)
    token_indices = sorted({
        index for start, end in spans for index, (left, right) in enumerate(offsets)
        if left < right and left < end and right > start
    })
    if not token_indices:
        raise ValueError(f"No tokens found for reference term: {term!r}")
    start, end = spans[0]
    links = []
    for index in token_indices:
        left, right = offsets[index]
        if not (left < end and right > start):
            continue
        candidate_index = int(best_indices[index])
        candidate_left, candidate_right = candidate_offsets[candidate_index]
        links.append({
            "reference_piece": text[left:right], "reference_token_index": index,
            "candidate_piece": candidate[candidate_left:candidate_right],
            "candidate_token_index": candidate_index,
            "candidate_character_span": [candidate_left, candidate_right],
            "candidate_special_token": candidate_left == candidate_right,
            "cosine": float(best_scores[index]),
        })
    return {
        "recall": sum(float(best_scores[index]) for index in token_indices) / len(token_indices),
        "occurrences": len(spans), "token_count": len(token_indices),
        "first_occurrence_links": links,
    }


def verify_sources(cases):
    for case in cases:
        with Path(case["prediction_path"]).open(encoding="utf-8") as handle:
            line = next(value for index, value in enumerate(handle, 1)
                        if index == case["prediction_line"])
        row = json.loads(line)
        for field, original in (("candidate", "predicted_translation"),
                                ("reference", "ground_truth_translation")):
            text = row[original].strip()
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            if text != case[field] or digest != case[field + "_sha256"]:
                raise ValueError(f"Original saved text differs for {case['case_id']}/{field}.")
        canonical = reference_target_terms(
            reference=case["reference"], terminology=row["metadata"]["terminology"],
            term_groups=("refined",),
        )
        if list(canonical) != case["terms"]:
            raise ValueError(f"Term query differs from production selection for {case['case_id']}.")


def encode_checked(text, backend, fast_tokenizer, limit):
    import torch
    from bert_score.utils import get_bert_embedding

    encoded = fast_tokenizer(text, return_offsets_mapping=True, truncation=False)
    slow_ids = backend._tokenizer.encode(text, add_special_tokens=True, truncation=False)
    if encoded["input_ids"] != slow_ids:
        raise ValueError("Fast offset-tokenizer IDs differ from the metric tokenizer IDs.")
    if len(slow_ids) > limit:
        raise ValueError(f"Input exceeds {limit} tokens; refusing truncation.")
    idf = {token_id: 1.0 for token_id in slow_ids}
    idf[backend._tokenizer.cls_token_id] = 0.0
    idf[backend._tokenizer.sep_token_id] = 0.0
    embedding, mask, weights = get_bert_embedding(
        [text], backend._model, backend._tokenizer, idf,
        batch_size=1, device=backend.device,
    )
    if embedding.shape[1] != len(slow_ids):
        raise ValueError("Embedding length differs from the checked untruncated token sequence.")
    return {
        "embedding": embedding, "mask": mask, "weights": weights,
        "normalized": torch.nn.functional.normalize(embedding[0], dim=-1),
        "offsets": encoded["offset_mapping"], "tokens": len(slow_ids),
    }


def pair_scores(reference, candidate):
    from bert_score.utils import greedy_cos_idf

    precision, recall, f1 = greedy_cos_idf(
        reference["embedding"].clone(), reference["mask"], reference["weights"].clone(),
        candidate["embedding"].clone(), candidate["mask"], candidate["weights"].clone(),
    )
    return {"precision": float(precision[0]), "recall": float(recall[0]), "f1": float(f1[0])}


def score_cases(cases, model_path, threads):
    import torch
    from transformers import AutoTokenizer

    from chem_machine_translation.evaluation.aligned_bertscore import (
        LongContextBertScoreConfig,
        LongContextBertScoreScorer,
    )

    torch.set_num_threads(threads)
    scorer = LongContextBertScoreScorer(LongContextBertScoreConfig(
        model_name=str(model_path), num_layers=24, batch_size=1, device="cpu",
        max_input_tokens=8192, exclude_overlong_blocks=True,
    ))
    backend = scorer.bertscore._load()
    fast_tokenizer = AutoTokenizer.from_pretrained(model_path, use_fast=True, local_files_only=True)
    results = []
    for case in cases:
        started = time.perf_counter()
        candidate = encode_checked(case["candidate"], backend, fast_tokenizer, 8192)
        reference = encode_checked(case["reference"], backend, fast_tokenizer, 8192)
        term_text = "; ".join(case["terms"])
        term_query = encode_checked(term_text, backend, fast_tokenizer, 8192)
        document = scorer.score_document(case["candidate"], case["reference"],
                                         case["target_language"])
        reconstructed = pair_scores(reference, candidate)
        for field, official in (("precision", document.precision), ("recall", document.recall),
                                ("f1", document.score)):
            if official is None or not math.isclose(reconstructed[field], official, abs_tol=2e-5):
                raise ValueError(f"Token reconstruction differs from production {field}.")
        document_cosines = reference["normalized"] @ candidate["normalized"].T
        term_cosines = term_query["normalized"] @ candidate["normalized"].T
        document_scores, document_indices = document_cosines.max(dim=1)
        term_scores, term_indices = term_cosines.max(dim=1)
        terms = []
        for index, term in enumerate(case["terms"], 1):
            terms.append({
                "term_id": f"term-{index:02d}", "term": term,
                "candidate_exact_spans": occurrences(case["candidate"], term),
                "document_context": term_trace(
                    case["reference"], term, reference["offsets"], document_scores,
                    document_indices, case["candidate"], candidate["offsets"],
                ),
                "term_query_context": term_trace(
                    term_text, term, term_query["offsets"], term_scores,
                    term_indices, case["candidate"], candidate["offsets"],
                ),
            })
        results.append({
            **case, "document_score": reconstructed,
            "term_query_score": pair_scores(term_query, candidate), "term_results": terms,
            "tokens": {"candidate": candidate["tokens"], "reference": reference["tokens"],
                       "term_query": term_query["tokens"]},
            "production_config": document.config,
            "seconds": time.perf_counter() - started,
        })
        print(f"{case['case_id']} {case['direction']}: F1={document.score:.4f}, "
              f"{len(terms)} terms, {results[-1]['seconds']:.1f}s", flush=True)
    return results


def local_model_path(repo_id="BAAI/bge-m3"):
    from huggingface_hub import scan_cache_dir

    snapshots = [revision.snapshot_path for repo in scan_cache_dir().repos
                 if repo.repo_id == repo_id for revision in repo.revisions]
    if len(snapshots) != 1:
        raise ValueError(f"Expected exactly one cached snapshot for {repo_id}.")
    return snapshots[0]


def markdown_cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def render_report(payload, annotations):
    cases = payload["cases"]
    labels = Counter()
    for case in cases:
        review = annotations[case["case_id"]]
        if len(review["mapping"]) != len(case["term_results"]):
            raise ValueError(f"Incomplete mapping review for {case['case_id']}")
        if set(review["mapping"]) - {"Good", "Partial", "Bad"}:
            raise ValueError("Unknown mapping review label.")
        labels.update(review["mapping"])
        for term in case["term_results"]:
            if not term["candidate_exact_spans"] and term["term_id"] not in review["nonexact"]:
                identity = f"{case['case_id']}/{term['term_id']}"
                raise ValueError(f"Missing non-verbatim assessment: {identity}")
    term_count = sum(len(case["term_results"]) for case in cases)
    lines = [
        "# Long-Context BERTScore: Ten Real Candidate Term Reviews", "",
        "## Verdict", "",
        "**Do not use the current long-context BGE-M3 BERTScore as a stand-alone term-mapping "
        "verifier.** It gives high document similarity to these generally similar translations, "
        "but its greedy token links often do not identify the right term. The term-focused "
        "variant is useful additional evidence, not a calibrated correctness decision.", "",
        "The clearest failure is case 04: the original Portuguese source and French reference "
        "contain the article-2-D carbon-tetrachloride section; the saved French candidate omits "
        "that section. Nevertheless its document F1 is **0.9520**. Missing group II receives "
        "term-query recall **0.8186**, versus **0.8229** for present group I. A high score is not "
        "proof that a chemical entity or legal identifier was preserved.", "",
        f"This review covers **{len(cases)} real model outputs, five target languages, "
        f"and {term_count} final refined terms**. There are 48 literal matches, 15 non-verbatim "
        "concept-level variants and four absent terms. All four omissions are in case 04. "
        "The literal count is case-insensitive substring presence, not occurrence accuracy. "
        "Variant acceptability is provisional; it does not certify canonical legal terminology.",
        "",
        f"Qualitative first-occurrence token-map review: {labels['Good']} Good, "
        f"{labels['Partial']} Partial, {labels['Bad']} Bad. These are inspection labels, "
        "not measured population accuracy or independent expert annotations.", "",
        "## Method", "",
        f"- Scored at {payload['created_at']}; cached `BAAI/bge-m3` revision "
        f"`{payload['model_revision']}`, layer 24, CPU float32, IDF off, no baseline rescaling.",
        "- C means the actual saved candidate; T means the dataset reference translation. "
        "Only outer whitespace was stripped. Displayed full texts below are line-wrapped; "
        "the raw artifacts preserve the scored strings and SHA-256 hashes.",
        "- `long_context_bertscore` scores whole C against whole T, without sentence alignment. "
        "All inputs fit the 8192-token budget; no chunking, exclusions or truncation were used. "
        "Special tokens count toward that budget but have zero averaging weight.",
        "- Document F1/P/R were checked against the production scorer for every case. "
        "Token-level reconstruction agreed within absolute tolerance 0.00002. "
        "Fast-tokenizer offset IDs were required to match the scorer tokenizer IDs exactly.",
        "- Only `refined` terms occurring in T were inspected, never raw `llm` or `verified` "
        "candidates. Ten cases were selected deterministically from 200 eligible saved "
        "GPT-4.1-nano/mini outputs: lower then higher literal coverage per target language. "
        "Nine selected outputs are nano and one is mini. This deliberately contrasts easy "
        "and difficult cases, not a random or model-balanced benchmark.",
        "- Document-context term R is the mean of each term's T-token best cosines into full C, "
        "over all literal occurrences of that term in T. It exposes part of the document "
        "metric; it is not an additional trained term classifier.",
        "- Term-query R uses the same candidate embeddings against `; `-joined refined terms, "
        "the protocol of `long_context_term_bertscore_recall`. Each per-term query R averages "
        "that term's query-token matches; the overall query R is token-weighted, not the "
        "unweighted mean of table rows. Special tokens and semicolon separators are handled "
        "by the original BERTScore protocol. Context changes mean the two R columns are "
        "not interchangeable numerical scales.",
        "- Trace tables show only the first T occurrence and its first query occurrence. "
        "Repeated terms can therefore have aggregate R different from the displayed links. "
        "Each reference token chooses its best candidate token independently: order, "
        "contiguity, one-to-one mapping and matched phrase identity are not enforced.",
        "- Mapping judgments refer to the document-context trace: Good means the defining "
        "content is supported by appropriate candidate pieces; Partial means useful anchors "
        "mixed with wrong fragments; Bad means critical content or an identifier maps "
        "elsewhere. This is qualitative, AI-assisted text inspection, not blinded human "
        "gold labeling. Function-word/suffix leakage remains visible even in otherwise "
        "useful matches. Term-query traces are also provided, without claiming a second "
        "independent labeling exercise.", "",
        "Versions: " + ", ".join(f"`{name}={value}`"
                                   for name, value in payload["versions"].items()) + ".", "",
        "## Case Summary", "",
        "| Case | Direction | Model | C / T tokens | Doc F1 | Term-query R | Literal terms |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for case in cases:
        lines.append(
            f"| [{case['case_id']}](#{case['case_id']}) | {case['direction']} | {case['model']} | "
            f"{case['tokens']['candidate']} / {case['tokens']['reference']} | "
            f"{case['document_score']['f1']:.4f} | {case['term_query_score']['recall']:.4f} | "
            f"{case['exact_terms']}/{len(case['term_results'])} |"
        )
    lines += ["", "## Case-By-Case Evidence", ""]
    for case in cases:
        review = annotations[case["case_id"]]
        lines += [f"<a id=\"{case['case_id']}\"></a>", "",
                  f"### {case['case_id']}: {case['direction']}", "", review["summary"], "",
                  f"Saved input: [{case['prediction_path']}:{case['prediction_line']}]"
                  f"(../{case['prediction_path']}#L{case['prediction_line']}); "
                  f"source ID `{case['source_id']}`; model `{case['model']}`.", "",
                  f"Document P/R/F1: {case['document_score']['precision']:.4f} / "
                  f"{case['document_score']['recall']:.4f} / {case['document_score']['f1']:.4f}. "
                  f"Term-query R: {case['term_query_score']['recall']:.4f}.", "",
                  "| Refined reference term | Candidate expression / assessment | Doc-context R | "
                  "Term-query R | Doc token mapping |",
                  "| --- | --- | --- | --- | --- |"]
        for term, mapping in zip(case["term_results"], review["mapping"], strict=True):
            assessment = review["nonexact"].get(term["term_id"], "Present verbatim.")
            lines.append(f"| {markdown_cell(term['term'])} | {markdown_cell(assessment)} | "
                         f"{term['document_context']['recall']:.4f} | "
                         f"{term['term_query_context']['recall']:.4f} | {mapping} |")
        lines += ["", "<details>",
              "<summary>Inspect the actual greedy token mappings</summary>", ""]
        for term in case["term_results"]:
            lines += [f"**{term['term_id']}: {term['term']}**", ""]
            for name, context in (("Document context", "document_context"),
                                  ("Term-query context", "term_query_context")):
                lines += [name + ":", "", "| Reference piece | Best candidate piece | Cosine | "
                          "Candidate character span |", "| --- | --- | --- | --- |"]
                for link in term[context]["first_occurrence_links"]:
                    piece = ("[special token]" if link["candidate_special_token"]
                             else link["candidate_piece"])
                    lines.append(f"| `{markdown_cell(link['reference_piece'])}` | "
                                 f"`{markdown_cell(piece)}` | {link['cosine']:.4f} | "
                                 f"{link['candidate_character_span']} |")
                lines.append("")
        lines += ["</details>", "", "<details>",
                  "<summary>Read the full candidate C and reference T</summary>", ""]
        for name, field in (("Candidate C", "candidate"), ("Reference T", "reference")):
            wrapped = "\n".join(textwrap.fill(line, width=100, break_long_words=False,
                                              break_on_hyphens=False)
                                for line in case[field].splitlines())
            lines += [f"**{name}**", "", "```text", wrapped, "```", "",
                      f"SHA-256: `{case[field + '_sha256']}`.", ""]
        lines += ["</details>", ""]
    lines += [
        "## Interpretation And Next Decision", "",
        "1. Document BERTScore is a broad similarity measure. Case 04 demonstrates that "
        "a high aggregate can coexist with omission of a specific chemical/legal section.",
        "2. Some terms map usefully: case 06's European Economic Community and case 07's "
        "Council of Europe have appropriate content links. But case 08's entry-into-force "
        "term maps to unrelated fragments despite document-context R 0.9806.",
        "3. The term-query variant lowers some omitted-entity scores, but misses fine "
        "distinctions. Case 04's group II/I scores are nearly identical. Across cases, the "
        "correct German Community term in case 06 has query R 0.7214, below missing French "
        "group II at 0.8186. A universal threshold would not separate these examples.",
        "4. Keep these scores as soft diagnostics, not term-level pass/fail or a claimed "
        "probability. Exact/variant matching supplies useful positive evidence, while "
        "multiword spans, chemical identity and legal numbers need explicit checks. "
        "Choosing or calibrating an improved term verifier requires a separate labeled "
        "evaluation, including near-miss entities, omissions, morphology and numbers.",
        "5. This is only ten legal-domain cases across five European languages and two "
        "closely related models; one case contains all four term omissions. Most inputs "
        "are 500-800 tokens, not near the 8192 limit. It does not validate very long "
        "documents, other domains, Chinese/Japanese/Russian or population-level accuracy. "
        "Some pairs share underlying document/chunk content across language directions; "
        "these are ten distinct prediction rows, not ten independent source documents.", "",
        "## Artifacts And Reproduction", "",
        "- [Frozen pairs, source rows and hashes]"
        "(../reports/long_context_term_review/selected_cases.json)",
        "- [Raw scores and both token-trace protocols]"
        "(../reports/long_context_term_review/scores.json)",
        "- [Qualitative review annotations]"
        "(../reports/long_context_term_review/review_annotations.json)",
        "- [Review script](../scripts/review_long_context_bertscore_terms.py)",
        "- [Four-metric introduction](document-metrics-quickstart.md)", "",
        "Score fresh into a new output directory using the saved prediction inputs and a local "
        "BGE-M3 cache; this makes no translation or judge calls:", "", "```powershell",
        "uv run --no-sync python scripts/review_long_context_bertscore_terms.py `",
        "  --output-dir reports/long_context_term_review_reproduction", "```", "",
        "Regenerate this document from the existing scored artifacts and saved annotations "
        "without loading any model:", "", "```powershell",
        "uv run --no-sync python scripts/review_long_context_bertscore_terms.py --render-only",
        "```", "",
    ]
    return "\n".join(lines).rstrip() + "\n"


def render_ablation(payload):
    results = payload["cases"]
    original = results[0]
    term = payload["term"]
    selected = [next(row for row in result["term_results"] if row["term"] == term)
                for result in results]
    measurements = [
        ("Whole-document F1", [row["document_score"]["f1"] for row in results]),
        ("All refined terms: query recall", [row["term_query_score"]["recall"] for row in results]),
        ("Selected term: document-context recall",
         [row["document_context"]["recall"] for row in selected]),
        ("Selected term: term-query recall",
         [row["term_query_context"]["recall"] for row in selected]),
    ]
    lines = [
        "# Keep Versus Remove: A Controlled BERTScore Term Test", "",
        "## What We Changed", "",
        f"One real saved translation, `{original['direction']}`, model `{original['model']}`. "
        f"The selected final refined term is **{term}**. The reference T is identical in all "
        "three conditions; every other character of the candidate is unchanged.", "",
        "1. **Kept:** the original saved candidate, with the term present.",
        f"2. **Removed:** delete its {len(payload['original_spans'])} literal occurrence(s), "
        "leaving the surrounding text untouched.",
        f"3. **Wrong term:** replace the same span(s) with **{payload['replacement']}**.", "",
        "The second and third candidates are deliberately edited experimental controls, "
        "not new model translations. No translation calls were made.", "",
        "## Results", "",
        "Higher scores are better. The differences below are raw score changes, not "
        "percentages or probabilities of correct translation.", "",
        "| Measurement | Kept | Removed | Wrong term | Kept minus removed | Kept minus wrong |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for name, values in measurements:
        kept, removed, wrong = values
        lines.append(f"| {name} | {kept:.6f} | {removed:.6f} | {wrong:.6f} | "
                     f"{kept - removed:+.6f} | {kept - wrong:+.6f} |")
    lines += ["", "**Did keeping the term improve the score?**", ""]
    for name, values in measurements:
        difference = values[0] - values[1]
        verdict = ("No distinguishable change at tolerance 0.000001" if abs(difference) <= 1e-6
                   else "Yes" if difference > 0 else "No; removal scored higher")
        lines.append(f"- {name}: **{verdict}**, difference {difference:+.6f}.")
    lines += ["", "## Read The Changed Passage", ""]
    position = payload["original_spans"][0][0]
    for result in results:
        start = max(0, position - 100)
        snippet = result["candidate"][start:position + len(term) + 120]
        lines += [f"**{result['condition']}**", "", "```text", snippet, "```", ""]
    lines += ["## Where The Selected Term Tokens Matched", "",
              "These are the same greedy reference-to-candidate matches used in the earlier "
              "review, not an added phrase-aligner. Inspect both the score change and "
              "whether the surviving matches actually name the correct concept.", ""]
    for result, trace in zip(results, selected, strict=True):
        lines += [f"### {result['condition']}", ""]
        for label, context in (("Full reference context", "document_context"),
                               ("Term-list query context", "term_query_context")):
            lines += [label + ":", "", "| Reference piece | Best candidate piece | Cosine |",
                      "| --- | --- | --- |"]
            for link in trace[context]["first_occurrence_links"]:
                piece = ("[special token]" if link["candidate_special_token"]
                         else link["candidate_piece"])
                lines.append(f"| `{markdown_cell(link['reference_piece'])}` | "
                             f"`{markdown_cell(piece)}` | {link['cosine']:.6f} |")
            lines.append("")
    lines += [
        "## How To Interpret This", "",
        "A positive kept-minus-removed difference is evidence that the metric responds "
        "in the expected direction for this one edit. The selected-term rows are the most "
        "direct test of term sensitivity; a small whole-document change is unsurprising "
        "when only a few tokens change in a much longer translation.", "",
        "This does not establish a correctness threshold or validate the metric generally. "
        "The remaining text still discusses substances that deplete the ozone layer, "
        "so deleting this literal phrase does not remove every expression of the concept. "
        "Deletion also creates a grammatical gap. The wrong-term replacement supplies an "
        "additional control, but changes wording and length. Further tests should cover "
        "other terms, languages, valid synonyms, repeated mentions and near-miss identities.", "",
        "## Provenance", "",
        f"- Original input: [{original['prediction_path']}:{original['prediction_line']}]"
        f"(../{original['prediction_path']}#L{original['prediction_line']}).",
        f"- BGE-M3 revision `{payload['model_revision']}`, layer 24, CPU, IDF off, "
        "no baseline rescaling; all inputs checked below 8192 tokens without truncation.",
        "- Every document score was reconstructed and checked against production scoring. "
        "The original saved texts and refined term list were verified before editing.",
        "- [All three scored texts, scores, hashes and token traces]"
        "(../reports/long_context_term_review/term_ablation_scores.json)",
        "- [Original ten-case review](long-context-bertscore-term-review.md)", "",
        "```powershell", "uv run --no-sync python scripts/review_long_context_bertscore_terms.py `",
        "  --term-ablation", "```", "",
        "Existing ablation scores are reused rather than rerunning the model.", "",
    ]
    return "\n".join(lines).rstrip() + "\n"


def run_term_ablation(args):
    frozen = json.loads((args.output_dir / "selected_cases.json").read_text(encoding="utf-8"))
    original = next(row for row in frozen["cases"] if row["case_id"] == "case-02")
    verify_sources([original])
    term, replacement = "ozone depletion", "water contamination"
    output = args.output_dir / "term_ablation_scores.json"
    if output.exists():
        payload = json.loads(output.read_text(encoding="utf-8"))
        if payload["original_candidate_sha256"] != original["candidate_sha256"]:
            raise ValueError("Existing ablation scores refer to a different original candidate.")
        print(f"Reusing {output}")
    else:
        variants = build_term_ablation(original, term, replacement)
        model_path = args.model_path or local_model_path()
        results = score_cases(variants, model_path, args.threads)
        payload = {
            "term": term, "replacement": replacement,
            "original_spans": occurrences(original["candidate"], term),
            "original_candidate_sha256": original["candidate_sha256"],
            "model_revision": model_path.name,
            "created_at": datetime.now(timezone.utc).isoformat(), "cases": results,
        }
        output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
                          encoding="utf-8")
    report = Path("docs/long-context-bertscore-term-ablation.md")
    report.write_text(render_ablation(payload), encoding="utf-8")
    print(f"Wrote {report}")


def compare_ablation_metrics(baseline, aligned):
    conditions = ("kept", "removed", "wrong_term")
    old = {row["condition"]: row for row in baseline["cases"]}
    new = {row["condition"]: row for row in aligned["cases"]}
    if (set(old) != set(conditions) or set(new) != set(conditions)
            or len(baseline["cases"]) != 3 or len(aligned["cases"]) != 3):
        raise ValueError("Exactly one result for each of the three conditions is required.")
    for condition in conditions:
        for field in ("candidate", "reference", "source", "candidate_sha256", "reference_sha256"):
            if old[condition][field] != new[condition][field]:
                raise ValueError(f"Different {field} for condition {condition}.")
    measurements = [
        ("long_context_bertscore", "Whole-document BGE-M3 F1",
         [old[condition]["document_score"]["f1"] for condition in conditions]),
        ("long_context_term_bertscore_recall", "All refined terms: BGE-M3 recall",
         [old[condition]["term_query_score"]["recall"] for condition in conditions]),
    ]
    for metric, label in (("sentalign_bertscore", "SentAlign + XLM-R-large BERTScore F1"),
                          ("sentalign_comet", "SentAlign + COMET")):
        measurements.append((metric, label, [new[condition]["scores"][metric]
                                             for condition in conditions]))
    rows = []
    for metric, label, values in measurements:
        if any(value is not None and not math.isfinite(value) for value in values):
            raise ValueError(f"Nonfinite score for {metric}.")
        kept, removed, wrong = values
        complete = all(value is not None for value in values)
        rows.append({
            "metric": metric, "label": label,
            "scores": dict(zip(conditions, values, strict=True)),
            "complete": complete,
            "kept_minus_removed": kept - removed if complete else None,
            "kept_minus_wrong": kept - wrong if complete else None,
            "prefers_kept_to_removed": kept > removed + 1e-6 if complete else None,
            "prefers_kept_to_wrong": kept > wrong + 1e-6 if complete else None,
            "strict_expected_order": (kept > removed + 1e-6 and removed > wrong + 1e-6
                                      if complete else None),
        })
    return rows


def score_aligned_ablation(baseline, output_dir, threads):
    import gc
    from dataclasses import asdict, replace

    import torch

    from chem_machine_translation.evaluation.aligned_bertscore import SentAlignBertScoreScorer
    from chem_machine_translation.evaluation.aligned_comet import SentAlignCometScorer
    from chem_machine_translation.experiment.config import (
        evaluation_config_from_mapping,
        load_mapping_from_file,
    )

    torch.set_num_threads(threads)
    torch.manual_seed(42)
    preset = Path("config/evaluation/document_metrics.toml")
    evaluation = evaluation_config_from_mapping(
        load_mapping_from_file(preset), base_dir=preset.parent,
    )
    bge = local_model_path()
    xlm = local_model_path("xlm-roberta-large")
    comet = local_model_path("Unbabel/wmt22-comet-da")
    checkpoints = sorted(comet.rglob("*.ckpt"))
    if not checkpoints:
        raise ValueError("The cached COMET snapshot has no checkpoint.")
    alignment = replace(
        evaluation.sentalign_comet, alignment_model=str(bge), comet_model=str(checkpoints[0]),
        alignment_cache=str((output_dir / "sentalign_embedding_cache").resolve()),
    )
    bertscore_config = replace(evaluation.sentalign_bertscore, model_name=str(xlm))
    merged = [{**case, "scores": {}, "aligned_details": {}} for case in baseline["cases"]]
    shared_aligner, shared_segmenter = None, None
    for metric in ("sentalign_comet", "sentalign_bertscore"):
        path = output_dir / f"term_ablation_{metric}.json"
        if path.exists():
            saved = json.loads(path.read_text(encoding="utf-8"))
            print(f"Reusing {path}", flush=True)
        else:
            scorer = (
                SentAlignCometScorer(alignment) if metric == "sentalign_comet"
                else SentAlignBertScoreScorer(
                    bertscore_config, alignment_config=alignment,
                    aligner=shared_aligner, segmenter=shared_segmenter,
                )
            )
            if metric == "sentalign_comet":
                from comet import load_from_checkpoint

                scorer.comet._model = load_from_checkpoint(str(checkpoints[0]))
            records = []
            for case in baseline["cases"]:
                started = time.perf_counter()
                if metric == "sentalign_comet":
                    result = scorer.score_document(
                        case["source"], case["candidate"], case["reference"],
                        source_language=case["direction"].split("-")[0],
                        target_language=case["target_language"],
                    )
                else:
                    result = scorer.score_document(
                        case["candidate"], case["reference"], case["target_language"],
                    )
                records.append({**case, "score": result.score, "details": asdict(result),
                                "seconds": time.perf_counter() - started})
                print(f"{metric} {case['case_id']}: {result.score}, "
                      f"{records[-1]['seconds']:.1f}s", flush=True)
            saved = {
                "metric": metric, "created_at": datetime.now(timezone.utc).isoformat(),
                "model_revisions": {"BAAI/bge-m3": bge.name, "xlm-roberta-large": xlm.name,
                                    "Unbabel/wmt22-comet-da": comet.name},
                "versions": {name: version(name) for name in (
                    "torch", "transformers", "bert-score", "unbabel-comet", "sentalign", "stanza",
                )},
                "cases": records,
            }
            path.write_text(json.dumps(saved, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8")
            if metric == "sentalign_comet":
                shared_aligner, shared_segmenter = scorer.aligner, scorer.segmenter
            del scorer
            gc.collect()
        if len(saved["cases"]) != len(merged):
            raise ValueError(f"Incomplete cached results for {metric}.")
        by_case = {case["case_id"]: case for case in saved["cases"]}
        if (len(by_case) != len(merged)
                or set(by_case) != {case["case_id"] for case in merged}):
            raise ValueError(f"Different or duplicate cached case IDs for {metric}.")
        for case in merged:
            record = by_case[case["case_id"]]
            for field in ("candidate", "reference", "source"):
                if record[field] != case[field]:
                    raise ValueError(f"Cached {metric} {field} belongs to a different experiment.")
            case["scores"][metric] = record["score"]
            case["aligned_details"][metric] = record["details"]
    return {"cases": merged}


def render_all_metric_ablation(baseline, aligned, rows):
    def number(value, signed=False):
        return "Unscored" if value is None else format(value, "+.6f" if signed else ".6f")

    lines = [
        "# Four Metrics: The Same Keep / Remove / Wrong-Term Test", "",
        "## What This Compares", "",
        "The existing Spanish-to-English GPT-4.1-nano candidate and reference are unchanged. "
        "We reuse all three saved conditions: keep **ozone depletion**, delete its single "
        "literal occurrence, or replace it with **water contamination**. The source and "
        "reference are fixed. Only the two SentAlign metrics are newly run; all earlier "
        "long-context scores, annotations, documents and HTML files are preserved.", "",
        "## All Four Metrics", "",
        "Higher is better within each row. **Do not compare score sizes or delta sizes "
        "between rows:** encoders, scoring models, input context and aggregation differ. "
        "The two basic checks are whether kept beats removed and whether kept beats wrong.", "",
        "| Metric | Kept | Removed | Wrong term | Kept minus removed | Kept minus wrong | "
        "Checks passed | Kept > removed > wrong? |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        values = [number(row["scores"][condition])
                  for condition in ("kept", "removed", "wrong_term")]
        passed = (f"{int(row['prefers_kept_to_removed']) + int(row['prefers_kept_to_wrong'])}/2"
                  if row["complete"] else "Not assessable")
        ordered = ("Yes" if row["strict_expected_order"] else "No") if row["complete"] else "N/A"
        lines.append(f"| {row['label']} | " + " | ".join(values) + " | "
                     f"{number(row['kept_minus_removed'], True)} | "
                     f"{number(row['kept_minus_wrong'], True)} | {passed} | {ordered} |")
    lines += ["", "## What Seems To Work Better Here?", ""]
    for row in rows:
        if not row["complete"]:
            assessment = "Cannot assess: at least one condition has no aggregate score."
        else:
            passed = int(row["prefers_kept_to_removed"]) + int(row["prefers_kept_to_wrong"])
            assessment = f"Passes {passed}/2 correct-term preference checks. "
            assessment += ("It ranks kept > removed > wrong."
                           if row["strict_expected_order"] else "It does not give that full order.")
        lines.append(f"- **{row['label']}:** {assessment}")
    lines += ["", "One three-condition example cannot establish a best metric. A larger raw "
              "drop is not evidence that one metric is better calibrated. A useful next "
              "comparison would measure preference accuracy over many terms and languages, "
              "plus valid synonyms and matched-size low-importance edits. The stricter "
              "three-way order is a diagnostic preference, not human-labelled ground truth: "
              "deletion also damages grammar, and omission versus substitution severity "
              "needs independent assessment.", "",
              "## Were The Edited Blocks Actually Scored?", "",
              "SentAlign re-aligns each variant. Counts and text are retained in the raw "
              "audits. Gaps contribute the configured zero score; excluded over-budget "
              "blocks do not contribute. A response caused by changed coverage or alignment "
              "must not be mistaken for an isolated scoring-model judgment.", "",
              "| Metric | Condition | Total / scored / excluded blocks | "
              "Reference-term block scores |", "| --- | --- | --- | --- |"]
    for case in aligned["cases"]:
        for metric, details in case["aligned_details"].items():
            blocks = details["blocks"]
            retained = [block for block in blocks if block["state"] == "matched"
                        and not block.get("excluded", False)]
            excluded = sum(bool(block.get("excluded", False)) for block in blocks)
            term_blocks = [block for block in blocks
                           if occurrences(block["reference"], baseline["term"])]
            scores = "; ".join(
                "Excluded" if block.get("excluded", False) else
                f"{number(block['score'])} ({block['state']})" for block in term_blocks
            ) or "No reference-term block found"
            lines.append(f"| {metric} | {case['condition']} | "
                         f"{len(blocks)} / {len(retained)} / {excluded} | {scores} |")
    lines += ["", "## Inputs And Method", "",
              "- SentAlign settings come from the four-metric preset: Stanza sentence "
              "segmentation, official SentAlign 2, BGE-M3/CLS, merge cap 8, cutoff 0.4.",
              "- SentAlign-BERTScore scores reference/candidate blocks with XLM-R-large "
              "layer 17 and a checked 512-token scoring budget, then aggregates block F1.",
              "- SentAlign-COMET aligns reference/source and reference/candidate, closes "
              "reference spans into consistent triplets, and scores complete blocks with "
              "wmt22-comet-da using a checked 510-token per-side budget.",
              "- Long-context BERTScore retains the previous BGE-M3 layer-24 whole-document "
              "F1 and all-refined-terms query recall. IDF remains off; this is not an IDF test.",
              "- All models are cached; this run is offline and makes no translation or "
              "judge calls. Actual revisions, versions and complete alignment details are "
              "saved separately for each newly added metric.",
              "- This single edit leaves other references to ozone-layer depletion in the "
              "text, and literal deletion creates a grammatical gap. Those limitations "
              "apply equally to all four metrics.", "",
              "## Earlier Results And Raw Evidence", "",
              "- [Earlier keep/remove BGE-M3 experiment](long-context-bertscore-term-ablation.md)",
              "- [Earlier ten-case multilingual review](long-context-bertscore-term-review.md)",
              "- [Combined comparison and preservation hashes]"
              "(../reports/long_context_term_review/all_metric_ablation_comparison.json)",
              "- [SentAlign-COMET scores and block audits]"
              "(../reports/long_context_term_review/term_ablation_sentalign_comet.json)",
              "- [SentAlign-BERTScore scores and block audits]"
              "(../reports/long_context_term_review/term_ablation_sentalign_bertscore.json)", "",
              "```powershell",
              "uv run --no-sync python scripts/review_long_context_bertscore_terms.py `",
              "  --compare-aligned", "```", "",
              "Existing per-metric results are reused; earlier artifacts are not overwritten.", ""]
    return "\n".join(lines).rstrip() + "\n"


def run_aligned_comparison(args):
    protected = [args.output_dir / name for name in (
        "selected_cases.json", "scores.json", "review_annotations.json",
        "term_ablation_scores.json",
    )]
    protected += [Path("docs") / (name + suffix)
                  for name in ("long-context-bertscore-term-review",
                               "long-context-bertscore-term-ablation")
                  for suffix in (".md", ".html")]
    before = {path.as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
              for path in protected if path.exists()}
    baseline = json.loads(
        (args.output_dir / "term_ablation_scores.json").read_text(encoding="utf-8"),
    )
    original = next(row for row in baseline["cases"] if row["condition"] == "kept")
    verify_sources([original])
    expected = build_term_ablation(original, baseline["term"], baseline["replacement"])
    for actual, rebuilt in zip(baseline["cases"], expected, strict=True):
        if (actual["condition"] != rebuilt["condition"]
            or actual["candidate"] != rebuilt["candidate"]):
            raise ValueError("Frozen ablation candidates differ from the controlled edits.")
    aligned = score_aligned_ablation(baseline, args.output_dir, args.threads)
    rows = compare_ablation_metrics(baseline, aligned)
    after = {path: hashlib.sha256(Path(path).read_bytes()).hexdigest() for path in before}
    if before != after:
        raise ValueError("An earlier result artifact changed during the comparison.")
    output = args.output_dir / "all_metric_ablation_comparison.json"
    output.write_text(json.dumps({
        "term": baseline["term"], "replacement": baseline["replacement"],
        "rows": rows, "previous_artifact_sha256": after,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report = Path("docs/all-metric-term-ablation-comparison.md")
    report.write_text(render_all_metric_ablation(baseline, aligned, rows), encoding="utf-8")
    print(f"Wrote {report}")


def main():
    parser = argparse.ArgumentParser(description="Review actual saved multilingual candidates.")
    parser.add_argument("--predictions", type=Path, nargs="+", default=DEFAULT_PREDICTIONS)
    parser.add_argument("--output-dir", type=Path, default=Path("reports/long_context_term_review"))
    parser.add_argument("--select-only", action="store_true")
    parser.add_argument("--model-path", type=Path)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--render-only", action="store_true")
    parser.add_argument("--term-ablation", action="store_true")
    parser.add_argument("--compare-aligned", action="store_true")
    parser.add_argument("--report", type=Path,
                        default=Path("docs/long-context-bertscore-term-review.md"))
    args = parser.parse_args()
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    if args.compare_aligned:
        run_aligned_comparison(args)
        return
    if args.term_ablation:
        run_term_ablation(args)
        return
    if args.render_only:
        payload = json.loads((args.output_dir / "scores.json").read_text(encoding="utf-8"))
        verify_sources(payload["cases"])
        annotations = json.loads((args.output_dir / "review_annotations.json").read_text(
            encoding="utf-8",
        ))
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(render_report(payload, annotations), encoding="utf-8")
        print(f"Wrote {args.report}")
        return
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / "selected_cases.json"
    if not output.exists():
        candidates, inventory = collect_candidates(args.predictions)
        payload = {
            "selection": "Two per target language: lower then higher exact refined-term coverage; "
                         "distinct source IDs; deterministic ties by text length, file and line. "
                         "Purposive diagnostics, not a random quality sample.",
            "eligible_rows": len(candidates), "inventory": inventory,
            "cases": select_cases(candidates),
        }
        output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
                  encoding="utf-8")
    payload = json.loads(output.read_text(encoding="utf-8"))
    if args.select_only:
        print(json.dumps({"output": output.as_posix(), "eligible_rows": payload["eligible_rows"],
                          "cases": len(payload["cases"])}, indent=2))
        return
    result_path = args.output_dir / "scores.json"
    if result_path.exists():
        raise FileExistsError(f"Refusing to overwrite {result_path}.")
    model_path = args.model_path or local_model_path()
    verify_sources(payload["cases"])
    results = score_cases(payload["cases"], model_path, args.threads)
    result_path.write_text(json.dumps({
        "created_at": datetime.now(timezone.utc).isoformat(),
        "model": "BAAI/bge-m3", "model_revision": model_path.name,
        "versions": {name: version(name) for name in ("torch", "transformers", "bert-score")},
        "selection": payload["selection"], "cases": results,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(results)} scored cases to {result_path}")


if __name__ == "__main__":
    main()