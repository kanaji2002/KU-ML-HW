"""Compare Qwen2.5-0.5B-Instruct vs Qwen2.5-1.5B-Instruct results across
top-k x compression conditions, including the top-k=0 (No-Evidence) baseline.
Reads summary.csv / classification_report.json for each model and writes
comparison figures to analyze/figures/ (and a copy to Paper/figures/, so the
report's \\includegraphics paths stay in sync without a manual copy step).
"""
import json
import shutil
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = Path(__file__).resolve().parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
PAPER_FIG_DIR = ROOT / "Paper" / "figures"


def save(fig, fname):
    path = FIG_DIR / fname
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    if PAPER_FIG_DIR.is_dir():
        shutil.copy(path, PAPER_FIG_DIR / fname)
    print(f"wrote {path}")

MODEL_DIRS = {
    "Qwen2.5-0.5B": ROOT / "results_archive" / "qwen2.5-0.5b-instruct",
    "Qwen2.5-1.5B": ROOT / "results_archive" / "qwen2.5-1.5b-instruct",
}
SOURCES = {m: d / "summary.csv" for m, d in MODEL_DIRS.items()}
REPORT_SOURCES = {m: d / "classification_report.json" for m, d in MODEL_DIRS.items()}

MODEL_COLOR = {"Qwen2.5-0.5B": "#4C72B0", "Qwen2.5-1.5B": "#DD8452"}
COMP_STYLE = {False: {"linestyle": "--", "marker": "o", "label_suffix": "compression Off"},
              True: {"linestyle": "-", "marker": "s", "label_suffix": "compression On"}}

TOP_KS = [0, 1, 3, 5, 10]
LABELS = ["SUPPORTS", "REFUTES", "NOT ENOUGH INFO"]


def load_all():
    frames = []
    for model, path in SOURCES.items():
        df = pd.read_csv(path)
        df["model"] = model
        frames.append(df)
    return pd.concat(frames, ignore_index=True)


def load_reports():
    reports = {}
    for model, path in REPORT_SOURCES.items():
        with open(path, encoding="utf-8") as f:
            reports[model] = json.load(f)
    return reports


def line_plot(df, metric, title, ylabel, fname, ylim=None):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    for model in SOURCES:
        for comp in (False, True):
            sub = df[(df["model"] == model) & (df["compression"] == comp)].sort_values("top_k")
            style = COMP_STYLE[comp]
            ax.plot(
                sub["top_k"], sub[metric],
                color=MODEL_COLOR[model],
                linestyle=style["linestyle"],
                marker=style["marker"],
                label=f"{model} ({style['label_suffix']})",
            )
    ax.set_xlabel("Retrieval top-k")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.set_xticks(TOP_KS)
    if ylim:
        ax.set_ylim(*ylim)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, fname)


def tokens_plot(df, fname):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    for model in SOURCES:
        sub_off = df[(df["model"] == model) & (df["compression"] == False)].sort_values("top_k")
        sub_on = df[(df["model"] == model) & (df["compression"] == True)].sort_values("top_k")
        ax.plot(sub_off["top_k"], sub_off["avg_original_tokens"],
                color=MODEL_COLOR[model], linestyle="--", marker="o",
                label=f"{model} original (= compression Off)")
        ax.plot(sub_on["top_k"], sub_on["avg_final_tokens"],
                color=MODEL_COLOR[model], linestyle="-", marker="s",
                label=f"{model} compressed (compression On)")
    ax.set_xlabel("Retrieval top-k")
    ax.set_ylabel("Avg input tokens")
    ax.set_title("Input tokens vs top-k (original vs compressed)")
    ax.set_xticks(TOP_KS)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    save(fig, fname)


def latency_plot(df, fname):
    fig, axes = plt.subplots(2, 1, figsize=(5.2, 6.4), sharex=True)
    for ax, model in zip(axes, SOURCES):
        sub = df[df["model"] == model].sort_values(["compression", "top_k"])
        width = 0.35
        x_off = [k - width / 2 for k in TOP_KS]
        x_on = [k + width / 2 for k in TOP_KS]
        off = sub[sub["compression"] == False].sort_values("top_k")
        on = sub[sub["compression"] == True].sort_values("top_k")

        ax.bar(x_off, off["avg_llm_time"], width=width, color="#4C72B0", label="LLM time (Off)")
        ax.bar(x_on, on["avg_llm_time"], width=width, color="#DD8452", label="LLM time (On)")
        ax.bar(x_on, on["avg_compression_time"], width=width, bottom=on["avg_llm_time"],
               color="#DD8452", alpha=0.4, hatch="//", label="Compression time (On)")

        ax.set_title(model)
        ax.set_ylabel("Avg time per evaluation (s)")
        ax.set_xticks(TOP_KS)
        ax.grid(True, axis="y", alpha=0.3)
    axes[-1].set_xlabel("Retrieval top-k")
    axes[0].legend(fontsize=8)
    fig.suptitle("Latency breakdown: LLM inference time vs compression overhead")
    fig.tight_layout()
    save(fig, fname)


def confusion_matrix_plot(reports, fname, conditions=(0, 1, 10)):
    """Grid of confusion-matrix heatmaps: rows=model, cols=selected top-k
    (compression=False), to show how misclassification patterns shift with
    retrieval depth and model scale."""
    fig, axes = plt.subplots(len(MODEL_DIRS), len(conditions),
                              figsize=(3.2 * len(conditions), 3.2 * len(MODEL_DIRS)))
    for row, model in enumerate(MODEL_DIRS):
        for col, k in enumerate(conditions):
            ax = axes[row][col]
            key = f"top_k={k},compression=False"
            cm = reports[model][key]["confusion_matrix"]
            mat = np.array([[cm[g][p] for p in LABELS] for g in LABELS])
            row_sums = mat.sum(axis=1, keepdims=True)
            norm = np.divide(mat, row_sums, out=np.zeros_like(mat, dtype=float), where=row_sums != 0)

            im = ax.imshow(norm, cmap="Blues", vmin=0, vmax=1)
            for i in range(3):
                for j in range(3):
                    color = "white" if norm[i, j] > 0.6 else "black"
                    ax.text(j, i, str(mat[i, j]), ha="center", va="center", color=color, fontsize=9)
            short = ["SUP", "REF", "NEI"]
            ax.set_xticks(range(3)); ax.set_xticklabels(short, fontsize=8)
            ax.set_yticks(range(3)); ax.set_yticklabels(short, fontsize=8)
            if row == 0:
                ax.set_title(f"top-k={k}", fontsize=10)
            if col == 0:
                ax.set_ylabel(f"{model}\nGold label", fontsize=9)
            if row == len(MODEL_DIRS) - 1:
                ax.set_xlabel("Predicted", fontsize=9)
    fig.suptitle("Confusion matrices (compression Off): cell = count, shade = row-normalized rate")
    fig.tight_layout()
    save(fig, fname)


def per_class_recall_plot(reports, fname):
    fig, axes = plt.subplots(1, len(MODEL_DIRS), figsize=(6 * len(MODEL_DIRS), 4.5), sharey=True)
    class_colors = {"SUPPORTS": "#4C72B0", "REFUTES": "#DD8452", "NOT ENOUGH INFO": "#55A868"}
    for ax, model in zip(axes, MODEL_DIRS):
        for label in LABELS:
            for comp in (False, True):
                ys = []
                for k in TOP_KS:
                    key = f"top_k={k},compression={comp}"
                    ys.append(reports[model][key]["per_class"][label]["recall"])
                style = COMP_STYLE[comp]
                ax.plot(TOP_KS, ys, color=class_colors[label], linestyle=style["linestyle"],
                         marker=style["marker"], label=f"{label} ({style['label_suffix']})")
        ax.set_title(model)
        ax.set_xlabel("Retrieval top-k")
        ax.set_xticks(TOP_KS)
        ax.set_ylim(0, 1)
        ax.grid(True, alpha=0.3)
    axes[0].set_ylabel("Per-class Recall")
    axes[-1].legend(fontsize=7, loc="upper right")
    fig.suptitle("Per-class Recall vs top-k")
    fig.tight_layout()
    save(fig, fname)


def main():
    df = load_all()
    reports = load_reports()
    line_plot(df, "accuracy", "Answer Accuracy vs top-k", "Accuracy", "accuracy_vs_topk.png", ylim=(0, 1))
    line_plot(df, "macro_f1", "Macro-F1 vs top-k", "Macro-F1", "macro_f1_vs_topk.png", ylim=(0, 1))
    line_plot(df, "grounded_accuracy", "Grounded Accuracy vs top-k", "Grounded Accuracy", "grounded_accuracy_vs_topk.png", ylim=(0, 1))
    line_plot(df, "evidence_recall", "Evidence Recall@k vs top-k", "Evidence Recall@k", "evidence_recall_vs_topk.png", ylim=(0, 1))
    tokens_plot(df, "tokens_vs_topk.png")
    latency_plot(df, "latency_breakdown.png")
    confusion_matrix_plot(reports, "confusion_matrices.png")
    per_class_recall_plot(reports, "per_class_recall_vs_topk.png")


if __name__ == "__main__":
    main()
