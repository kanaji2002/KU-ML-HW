"""Main evaluation loop: for each sample x top-k x compression condition,
retrieve evidence, optionally compress it, run the LLM, and score the result.
Writes one JSON record per evaluation to results/raw_results.jsonl, and
writes results/summary.csv with per-condition averages.
"""
import argparse
import csv
import json
import time
from collections import defaultdict
from pathlib import Path

from dataset import load_sample
from retriever import rank_all
from compressor import compress
from llm import predict, count_tokens
from metrics import evaluate_sample, classification_report

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RAW_PATH = RESULTS_DIR / "raw_results.jsonl"
SUMMARY_PATH = RESULTS_DIR / "summary.csv"
CLASSIFICATION_REPORT_PATH = RESULTS_DIR / "classification_report.json"

TOP_KS = [1, 3, 5, 10]


def run(n_samples: int | None = None, top_ks=TOP_KS, out_path: Path = RAW_PATH, resume: bool = True):
    samples = load_sample()
    if n_samples is not None:
        samples = samples[:n_samples]

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    completed = set()
    if resume and out_path.exists():
        with open(out_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                r = json.loads(line)
                completed.add((r["id"], r["top_k"], r["compression"]))

    records = []
    total = len(samples) * len(top_ks) * 2
    done = len(completed)
    if done:
        print(f"resuming: {done}/{total} evaluations already in {out_path}")
    t0 = time.perf_counter()

    file_mode = "a" if (resume and out_path.exists()) else "w"
    with open(out_path, file_mode, encoding="utf-8") as f:
        for sample in samples:
            if all((sample["id"], k, c) in completed for k in top_ks for c in (False, True)):
                continue
            ranked = rank_all(sample["claim"], sample["candidate_pool"])
            for k in top_ks:
                if all((sample["id"], k, c) in completed for c in (False, True)):
                    continue
                retrieved = ranked[:k]
                evidence_texts = [d["text"] for d in retrieved]
                original_text = "\n".join(evidence_texts)
                original_tokens = count_tokens(original_text)

                for use_compression in (False, True):
                    if (sample["id"], k, use_compression) in completed:
                        continue
                    if use_compression:
                        context_text, compression_time = compress(evidence_texts)
                    else:
                        context_text, compression_time = original_text, 0.0
                    final_tokens = count_tokens(context_text)

                    prediction, _prompt_tokens, llm_time = predict(
                        sample["claim"], context_text
                    )
                    m = evaluate_sample(
                        prediction,
                        sample["label"],
                        sample["gold_evidence"],
                        sample["is_nei"],
                        retrieved,
                    )

                    record = {
                        "id": sample["id"],
                        "claim": sample["claim"],
                        "top_k": k,
                        "compression": use_compression,
                        "gold_label": sample["label"],
                        "is_nei": sample["is_nei"],
                        "gold_evidence": sample["gold_evidence"],
                        "retrieved_evidence": evidence_texts,
                        "context_used": context_text,
                        "prediction": prediction,
                        "correct": m["correct"],
                        "evidence_hit": m["evidence_hit"],
                        "grounded_correct": m["grounded_correct"],
                        "original_tokens": original_tokens,
                        "final_tokens": final_tokens,
                        "compression_time": round(compression_time, 4),
                        "llm_time": round(llm_time, 4),
                        "total_time": round(compression_time + llm_time, 4),
                    }
                    f.write(json.dumps(record, ensure_ascii=False) + "\n")
                    f.flush()
                    records.append(record)
                    done += 1
                    if done % 20 == 0 or done == total:
                        elapsed = time.perf_counter() - t0
                        print(f"[{done}/{total}] elapsed={elapsed:.1f}s")

    return records


def summarize(records=None, out_path: Path = SUMMARY_PATH, report_path: Path = CLASSIFICATION_REPORT_PATH):
    if records is None:
        records = [json.loads(line) for line in open(RAW_PATH, encoding="utf-8")]

    groups = defaultdict(list)
    for r in records:
        groups[(r["top_k"], r["compression"])].append(r)

    rows = []
    reports = {}
    for (k, comp) in sorted(groups, key=lambda x: (x[0], x[1])):
        rs = groups[(k, comp)]
        n = len(rs)
        n_evidence_eligible = sum(1 for r in rs if r["evidence_hit"] is not None)
        rows.append({
            "top_k": k,
            "compression": comp,
            "n": n,
            "accuracy": sum(r["correct"] for r in rs) / n,
            "evidence_recall": (
                sum(r["evidence_hit"] for r in rs if r["evidence_hit"] is not None)
                / n_evidence_eligible if n_evidence_eligible else float("nan")
            ),
            "grounded_accuracy": sum(r["grounded_correct"] for r in rs) / n,
            "macro_f1": classification_report(rs)["macro_f1"],
            "avg_original_tokens": sum(r["original_tokens"] for r in rs) / n,
            "avg_final_tokens": sum(r["final_tokens"] for r in rs) / n,
            "avg_compression_time": sum(r["compression_time"] for r in rs) / n,
            "avg_llm_time": sum(r["llm_time"] for r in rs) / n,
            "avg_total_time": sum(r["total_time"] for r in rs) / n,
        })
        reports[f"top_k={k},compression={comp}"] = classification_report(rs)

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(reports, f, ensure_ascii=False, indent=2)

    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=None, help="limit number of samples (pilot run)")
    parser.add_argument("--topk", type=int, nargs="+", default=TOP_KS)
    parser.add_argument("--out", type=str, default=str(RAW_PATH))
    args = parser.parse_args()

    out_path = Path(args.out)
    run(n_samples=args.n, top_ks=args.topk, out_path=out_path)
    all_recs = [json.loads(line) for line in open(out_path, encoding="utf-8")]
    rows = summarize(all_recs, out_path=SUMMARY_PATH if args.n is None else RESULTS_DIR / "summary_pilot.csv")
    for row in rows:
        print(row)
