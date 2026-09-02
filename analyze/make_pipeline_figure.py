"""Redraw the pipeline / analysis-flow figure for the paper (English labels),
styled like a hand-built PowerPoint/SmartArt process diagram (solid flat-color
boxes, soft drop shadows, bold white labels) rather than a matplotlib chart.
Reflects the final design: top-k in {0,1,3,5,10}, the compression branch, and
both evaluated LLMs. Writes Paper/figures/pipeline_overview.pdf (vector, for
LaTeX) and a .png copy (for quick preview).
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT_DIR = Path(__file__).resolve().parent.parent / "Paper" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# PowerPoint "Office" theme-ish flat palette.
BLUE = "#2E5FA3"
BLUE_LIGHT = "#7FA6D6"
ORANGE = "#ED7D31"
GREEN = "#548235"
GRAY = "#44546A"
TEXT_DARK = "#1F2933"
SHADOW = "#B9C2CE"

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.weight"] = "medium"


def box(ax, xy, w, h, text, fc=BLUE, fontsize=11, weight="bold", text_color="white",
        radius=0.10, shadow=True, edge=None, lw=0):
    x, y = xy
    if shadow:
        sh = FancyBboxPatch(
            (x + 0.06, y - 0.07), w, h,
            boxstyle=f"round,pad=0.0,rounding_size={radius}",
            linewidth=0, facecolor=SHADOW, edgecolor="none",
            zorder=1, alpha=0.65,
        )
        ax.add_patch(sh)
    b = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        linewidth=lw, edgecolor=edge if edge else "none", facecolor=fc,
        zorder=2,
    )
    ax.add_patch(b)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
             fontsize=fontsize, color=text_color, weight=weight, zorder=3,
             linespacing=1.4)
    return (x, y, w, h)


def arrow(ax, p0, p1, color=GRAY, lw=2.2, rad=0.0):
    a = FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=16,
                         color=color, linewidth=lw, zorder=1.5, shrinkA=0, shrinkB=0,
                         connectionstyle=f"arc3,rad={rad}", capstyle="round",
                         joinstyle="round")
    ax.add_patch(a)


def right_mid(b):
    x, y, w, h = b
    return (x + w, y + h / 2)


def left_mid(b):
    x, y, w, h = b
    return (x, y + h / 2)


def bottom_mid(b):
    x, y, w, h = b
    return (x + w / 2, y)


def main():
    fig, ax = plt.subplots(figsize=(15.5, 7.4))
    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 7.4)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    # ---------------- top row: pipeline ----------------
    y_top = 5.5
    h_top = 1.2

    b_claim = box(ax, (0.15, y_top), 1.5, h_top, "Claim", fc=GRAY, fontsize=17)
    b_retr = box(ax, (2.0, y_top), 2.4, h_top,
                 "BM25 Retriever\n(closed per-claim\ncandidate pool)", fc=BLUE, fontsize=13)
    b_topk = box(ax, (4.75, y_top), 2.15, h_top,
                 "Top-$k$ Evidence\n$k \\in \\{0,1,3,5,10\\}$", fc=BLUE, fontsize=14)

    grp_x, grp_y, grp_w, grp_h = 7.25, y_top - 0.75, 2.55, 2.7
    ax.add_patch(FancyBboxPatch((grp_x, grp_y), grp_w, grp_h,
                                 boxstyle="round,pad=0.0,rounding_size=0.16",
                                 linewidth=0, facecolor="#DCE6F2", edgecolor="none", zorder=0.5))
    ax.text(grp_x + grp_w / 2, grp_y + grp_h + 0.2, "Prompt Compression",
            ha="center", va="bottom", fontsize=14, color=BLUE, weight="bold")
    b_comp_off = box(ax, (grp_x + 0.22, y_top + 0.54), grp_w - 0.44, 0.76, "Off",
                      fc=BLUE_LIGHT, fontsize=14)
    b_comp_on = box(ax, (grp_x + 0.22, y_top - 0.54), grp_w - 0.44, 0.76,
                     "On\n(LLMLingua-2)", fc=BLUE_LIGHT, fontsize=13)

    b_llm = box(ax, (10.1, y_top), 2.7, h_top,
                "LLM (frozen, greedy)\nQwen2.5-0.5B-Instruct\nQwen2.5-1.5B-Instruct",
                fc=GRAY, fontsize=12.5)
    b_pred = box(ax, (13.05, y_top), 1.7, h_top,
                 "Prediction\nSUPPORTS /\nREFUTES / NEI", fc=ORANGE, fontsize=12)

    arrow(ax, right_mid(b_claim), left_mid(b_retr))
    arrow(ax, right_mid(b_retr), left_mid(b_topk))
    arrow(ax, right_mid(b_topk), (grp_x, y_top + h_top / 2))
    arrow(ax, (grp_x + grp_w, y_top + 0.92), (10.1, y_top + 0.92))
    arrow(ax, (grp_x + grp_w, y_top + 0.28), (10.1, y_top + 0.28))
    arrow(ax, right_mid(b_llm), left_mid(b_pred))

    ax.text(5.825, y_top - 0.35,
            "larger $k$  $\\rightarrow$  higher evidence recall,\nmore tokens, more distractors",
            ha="center", va="top", fontsize=10.5, color=TEXT_DARK, style="italic")

    # ---------------- gold-data inputs ----------------
    y_gold = 2.85
    b_gold_ev = box(ax, (0.9, y_gold), 2.35, 0.72, "Gold Evidence\n(dataset)",
                     fc=ORANGE, fontsize=12, weight="bold")
    b_gold_lbl = box(ax, (13.15, y_gold), 2.35, 0.72, "Gold Label\n(dataset)",
                      fc=ORANGE, fontsize=12, weight="bold")

    # ---------------- bottom row: metrics ----------------
    y_bot = 0.3
    h_bot = 1.4
    b_ev_metric = box(ax, (2.9, y_bot), 4.1, h_bot,
                       "Evidence Recall@$k$\nGrounded Accuracy",
                       fc=GREEN, fontsize=14.5)
    b_cost = box(ax, (7.4, y_bot), 3.6, h_bot,
                 "Computational Cost\nInput Tokens; Compression /\nLLM / Total Latency",
                 fc=GREEN, fontsize=12.8)
    b_acc = box(ax, (11.4, y_bot), 4.1, h_bot,
                "Answer Accuracy\nMacro-F1 / Confusion Matrix",
                fc=GREEN, fontsize=13.5)

    arrow(ax, bottom_mid(b_topk), (5.6, y_bot + h_bot), color=BLUE)
    arrow(ax, bottom_mid(b_gold_ev), (3.5, y_bot + h_bot), color=ORANGE)
    arrow(ax, bottom_mid((grp_x, grp_y, grp_w, grp_h)), (8.45, y_bot + h_bot), color=BLUE)
    arrow(ax, bottom_mid(b_llm), (9.6, y_bot + h_bot), color=GRAY)
    arrow(ax, bottom_mid(b_pred), (12.15, y_bot + h_bot), color=ORANGE)
    arrow(ax, bottom_mid(b_gold_lbl), (14.85, y_bot + h_bot), color=ORANGE)

    fig.tight_layout()
    pdf_path = OUT_DIR / "pipeline_overview.pdf"
    png_path = OUT_DIR / "pipeline_overview.png"
    fig.savefig(pdf_path, facecolor=fig.get_facecolor())
    fig.savefig(png_path, dpi=220, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"wrote {pdf_path}")
    print(f"wrote {png_path}")


if __name__ == "__main__":
    main()
