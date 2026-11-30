"""Plot the within-band reference distribution for the two Amazon Q records."""
from conditional import AMAZON_MAY, AMAZON_JULY
from compare import read
from run import ROOT
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt



def main():
    pair, = (r for r in read("conditional_ranges.csv")
             if (r["earlier"], r["later"]) == (AMAZON_MAY, AMAZON_JULY))
    lo, hi = int(pair["reference_low"]), int(pair["reference_high"])
    actual = int(pair["observed_losses"])
    counts = [(int(r["losses"]), float(r["probability"])) for r in read("amazon_reference.csv")]
    visible = [(x, p) for x, p in counts if p >= 0.0001 or x == actual]
    fig, ax = plt.subplots(figsize=(5.8, 2.4))
    fig.subplots_adjust(bottom=.23, top=.91, right=.97, left=.12)
    for x, probability in visible:
        ax.bar(x, 100 * probability, width=.86, color="#27576d" if lo <= x <= hi else "#aabdc4")
    ax.axvline(actual, color="#954326", lw=1.6)
    ax.text(actual + .35, 14, f"Observed: {actual}", color="#843917", va="top", fontsize=10)
    ax.text(.985, .93, f"Central 95%: {lo}–{hi}", ha="right", va="top",
            transform=ax.transAxes, color="#244d63", fontsize=10)
    ax.set_xlabel("Earlier resolutions lost (issues)")
    ax.set_ylabel("Probability (%)")
    ax.set_ylim(bottom=0, top=16)
    ax.set_xlim(visible[0][0] - .8, visible[-1][0] + .8)
    ax.spines[["right", "top"]].set_visible(False)
    fig.savefig(ROOT / "figure.png", dpi=320, facecolor="white")
    plt.close(fig)
if __name__ == "__main__":
    main()
