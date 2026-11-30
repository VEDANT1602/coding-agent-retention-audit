"""Draw the pooled historical loss counts and the separate repeat-study scatter."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from compare import read
from run import ROOT


def pooled_losses():
    rows = read("loss_shares.csv")
    labels = [f"{r['other_wins_min']}–{r['other_wins_max']}" for r in rows]
    values = [float(r["share_of_all_losses_pct"]) for r in rows]
    fig, ax = plt.subplots(figsize=(7.2, 2.6))
    bars = ax.bar(labels, values, color=["#29627b" if i < 2 else "#8da4ae" for i in range(len(labels))])
    for bar, r in zip(bars, rows):
        ax.annotate(f"{int(r['lost']):,}", (bar.get_x() + bar.get_width()/2, bar.get_height()),
                    xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8)
    ax.set(ylabel="Share of all losses (%)", xlabel="Other submissions passing the issue (out of 49)", ylim=(0, 18))
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(ROOT / "loss_shares.png", dpi=250, facecolor="white")
    plt.close(fig)


def repeated_runs():
    rows = read("repeats.csv")
    fig, ax = plt.subplots(figsize=(6.3, 2.9))
    for r in rows:
        x = float(r["pass1_pct"])
        y = float(r["loss_given_first_success_pct"])
        color = "#9c4d2d" if y > 10 else "#225b74"
        ax.scatter(x, y, s=29, color=color, zorder=3, edgecolor="white", linewidth=.5)
        if y > 10:
            ax.annotate(r["model"], (x, y), xytext=(4, 4), textcoords="offset points", fontsize=8)
    ax.set(xlabel="Pass@1 on SWE-bench Verified (%)", ylabel="Earlier passes lost on repeat (%)",
           xlim=(49, 84), ylim=(0, 18.5))
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=.2)
    fig.tight_layout()
    fig.savefig(ROOT / "repeat_scatter.png", dpi=250, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    pooled_losses()
    repeated_runs()
