"""Per-sample evaluation logic matching Strategy.md's metric definitions,
including the NEI handling rule (see Strategy.md)."""

LABELS = ["SUPPORTS", "REFUTES", "NOT ENOUGH INFO"]


def evidence_hit(gold_evidence: str, retrieved_docs: list[dict]) -> bool:
    """True if the full gold evidence text is present among retrieved docs.
    Not meaningful for NEI (no gold evidence) — callers should exclude NEI
    samples from Evidence Recall@k."""
    if not gold_evidence.strip():
        return False
    return any(doc["text"].strip() == gold_evidence.strip() for doc in retrieved_docs)


def grounded_correct(is_nei: bool, correct: bool, hit: bool) -> bool:
    if is_nei:
        return correct
    return correct and hit


def evaluate_sample(
    prediction: str,
    gold_label: str,
    gold_evidence: str,
    is_nei: bool,
    retrieved_docs: list[dict],
) -> dict:
    correct = prediction == gold_label
    hit = evidence_hit(gold_evidence, retrieved_docs) if not is_nei else None
    grounded = grounded_correct(is_nei, correct, bool(hit))
    return {
        "correct": int(correct),
        "evidence_hit": None if hit is None else int(hit),
        "grounded_correct": int(grounded),
    }


def confusion_matrix(records: list[dict]) -> dict:
    """3x3 confusion matrix: {gold_label: {predicted_label: count}}."""
    cm = {g: {p: 0 for p in LABELS} for g in LABELS}
    for r in records:
        cm[r["gold_label"]][r["prediction"]] += 1
    return cm


def classification_report(records: list[dict]) -> dict:
    """Per-class precision/recall/F1 and macro-F1 over `records`
    (each with 'gold_label' and 'prediction')."""
    cm = confusion_matrix(records)
    per_class = {}
    f1s = []
    for label in LABELS:
        tp = cm[label][label]
        fn = sum(cm[label][p] for p in LABELS) - tp
        fp = sum(cm[g][label] for g in LABELS) - tp
        precision = tp / (tp + fp) if (tp + fp) else 0.0
        recall = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
        per_class[label] = {"precision": precision, "recall": recall, "f1": f1}
        f1s.append(f1)
    return {
        "confusion_matrix": cm,
        "per_class": per_class,
        "macro_f1": sum(f1s) / len(f1s),
    }
