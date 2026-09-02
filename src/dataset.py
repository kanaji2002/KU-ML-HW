"""FEVER dataset loading, stratified sampling, and per-claim candidate-pool
construction for the closed-retrieval BM25 setting.

Source: Dzeniks/fever_3way (HF Hub) — a parquet-converted, class-balanced
version of the official FEVER dev set. label: 0=SUPPORTS, 1=REFUTES,
2=NOT ENOUGH INFO. `evidence` is the concatenation of gold evidence
sentences (empty string for NOT ENOUGH INFO, since no gold evidence exists).
"""
import json
import random
from pathlib import Path

from datasets import load_dataset

LABEL_NAMES = {0: "SUPPORTS", 1: "REFUTES", 2: "NOT ENOUGH INFO"}

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SAMPLE_PATH = DATA_DIR / "sampled_500.json"

SEED = 42
N_TOTAL = 500
N_PER_LABEL = 167  # 167 + 167 + 166 = 500
POOL_SIZE = 50  # candidate documents per claim (gold + distractors)


def _load_raw():
    return load_dataset("Dzeniks/fever_3way", split="validation")


def build_sample(seed: int = SEED, n_per_label: int = N_PER_LABEL, pool_size: int = POOL_SIZE, n_total: int = N_TOTAL):
    ds = _load_raw()
    by_label = {0: [], 1: [], 2: []}
    for row in ds:
        by_label[row["label"]].append(row)

    rng = random.Random(seed)
    for label in by_label:
        rng.shuffle(by_label[label])

    counts = {0: n_per_label, 1: n_per_label, 2: n_total - 2 * n_per_label}
    picked = []
    for label, n in counts.items():
        picked.extend(by_label[label][:n])
    rng.shuffle(picked)

    # Pool of all non-empty evidence documents (for distractor sampling),
    # keyed by row id so we can exclude a claim's own gold evidence.
    all_docs = [
        {"doc_id": r["id"], "text": r["evidence"]}
        for r in ds
        if r["evidence"].strip() != ""
    ]

    samples = []
    for r in picked:
        gold_text = r["evidence"].strip()
        is_nei = r["label"] == 2

        distractor_pool = [d for d in all_docs if d["doc_id"] != r["id"]]
        rng.shuffle(distractor_pool)
        n_distractors = pool_size if is_nei else pool_size - 1
        distractors = distractor_pool[:n_distractors]

        pool_docs = list(distractors)
        if not is_nei:
            pool_docs.append({"doc_id": r["id"], "text": gold_text})
        rng.shuffle(pool_docs)

        samples.append({
            "id": r["id"],
            "claim": r["claim"],
            "label": LABEL_NAMES[r["label"]],
            "gold_evidence": gold_text,
            "is_nei": is_nei,
            "candidate_pool": pool_docs,  # list[{doc_id, text}]
        })

    return samples


def load_sample(force_rebuild: bool = False):
    if SAMPLE_PATH.exists() and not force_rebuild:
        with open(SAMPLE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    samples = build_sample()
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(SAMPLE_PATH, "w", encoding="utf-8") as f:
        json.dump(samples, f, ensure_ascii=False, indent=2)
    return samples


if __name__ == "__main__":
    samples = load_sample(force_rebuild=True)
    from collections import Counter
    print("total:", len(samples))
    print(Counter(s["label"] for s in samples))
    print("example:", json.dumps(samples[0], ensure_ascii=False, indent=2)[:800])
