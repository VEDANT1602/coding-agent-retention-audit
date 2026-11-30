"""Plot feasible and observed losses for the two Amazon Q submissions in Figure 1."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent
EARLIER = "20240509_amazon-q-developer-agent-20240430-dev"
LATER = "20240721_amazon-q-developer-agent-20240719-dev"


def main():
    with (ROOT / "results.csv").open(encoding="utf-8", newline="") as stream:
        row, = (r for r in csv.DictReader(stream) if (r["earlier"], r["later"]) == (EARLIER, LATER))
    global_bounds = int(row["global_lo"]), int(row["global_hi"])
    project_bounds = int(row["project_lo"]), int(row["project_hi"])
    lost, cap = int(row["old_only"]), int(row["cap"])

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.3,
                         "axes.labelcolor": "#18262D", "text.color": "#18262D",
                         "xtick.color": "#40515A", "ytick.color": "#18262D"})
    fig, ax = plt.subplots(figsize=(4.2, 2.25))
    fig.subplots_adjust(left=0.29, right=0.955, top=0.93, bottom=0.28)
    line_color = "#37647B"
    for height, (lo, hi) in zip((2, 1), (global_bounds, project_bounds)):
        ax.hlines(height, lo, hi, lw=2.5, color=line_color)
        ax.vlines([lo, hi], height-0.09, height+0.09, lw=1.5, color=line_color)
        ax.annotate(f"{lo}–{hi}", (hi, height), xytext=(-1, 6),
                    textcoords="offset points", ha="right", color=line_color, fontsize=9)
    ax.axvline(cap, ymin=0, ymax=0.94, ls=(0, (2, 2)), lw=1.2, color="#9F4B2C", zorder=0)
    ax.annotate(f"Cap {cap}", (cap, -0.51), xytext=(-2, 0), textcoords="offset points",
                ha="right", va="center", fontsize=8.5, color="#853920")
    ax.scatter([lost], [0], marker="D", s=36, color="#163D3E", zorder=3)
    ax.annotate(f"{lost} lost", (lost, 0), xytext=(7, 0), textcoords="offset points",
                va="center", color="#163D3E", fontweight="bold", fontsize=9.2)
    ax.set_ylim(-0.71, 2.45)
    ax.set_xlim(-2, global_bounds[1]+4)
    ax.set_yticks([2, 1, 0], ["Overall totals", "12 project totals", "Paired verdicts"])
    ax.set_xticks([0, 32, 64, 96, 128])
    ax.set_xlabel("Earlier resolutions lost (issues)", labelpad=5)
    ax.tick_params(axis="y", length=0, pad=5, labelsize=9.1)
    ax.tick_params(axis="x", width=.7, length=3, pad=3, labelsize=8.5)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#89969D")
    fig.savefig(ROOT / "figure.png", dpi=400, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
