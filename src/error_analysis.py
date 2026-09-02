"""Extract misclassified examples from results/raw_results.jsonl and write
a human-readable error report (README Step7: >=5-10 concrete examples plus
a systematic breakdown by failure type)."""
import argparse
import json
from collections import Counter
from pathlib import Path

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RAW_PATH = RESULTS_DIR / "raw_results.jsonl"
OUT_PATH = RESULTS_DIR / "error_analysis.md"


def failure_type(r: dict) -> str:
    if r["prediction"] == r["gold_label"]:
        return "correct"
    if r["is_nei"]:
        return "nei_misclassified"
    if r["evidence_hit"] == 0:
        return "evidence_not_retrieved"
    if r["compression"] and r["evidence_hit"] == 1:
        return "evidence_retrieved_but_wrong_after_compression"
    return "evidence_retrieved_but_llm_reading_error"


def run(n_examples: int = 10, raw_path: Path = RAW_PATH, out_path: Path = OUT_PATH):
    records = [json.loads(line) for line in open(raw_path, encoding="utf-8")]
    for r in records:
        r["failure_type"] = failure_type(r)

    errors = [r for r in records if r["failure_type"] != "correct"]
    type_counts = Counter(r["failure_type"] for r in errors)

    lines = ["# Error Analysis\n"]
    lines.append(f"Total evaluations: {len(records)}, misclassified: {len(errors)} "
                 f"({len(errors)/len(records):.1%})\n")
    lines.append("## Failure type breakdown\n")
    for ftype, count in type_counts.most_common():
        lines.append(f"- {ftype}: {count}")
    lines.append("")

    lines.append(f"## {n_examples} example failures\n")
    for r in errors[:n_examples]:
        lines.append(f"### id={r['id']} top_k={r['top_k']} compression={r['compression']} "
                     f"({r['failure_type']})")
        lines.append(f"- Claim: {r['claim']}")
        lines.append(f"- Gold label: {r['gold_label']} / Prediction: {r['prediction']}")
        lines.append(f"- Gold evidence: {r['gold_evidence'] or '(none, NEI)'}")
        lines.append(f"- Retrieved evidence: {r['retrieved_evidence']}")
        lines.append(f"- Context fed to LLM: {r['context_used']}")
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out_path} ({len(errors)} errors, {len(type_counts)} failure types)")
    return type_counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=10)
    args = parser.parse_args()
    run(n_examples=args.n)
