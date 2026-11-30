"""Draw both sensitivity curves from the complete saved two-threshold grid."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent


def main():
    with (ROOT/"thresholds.csv").open(encoding="utf-8",newline="") as stream:
        rows=[{k:int(v) for k,v in row.items()} for row in csv.DictReader(stream)]
    fig,axes=plt.subplots(1,2,figsize=(7.0,2.85),constrained_layout=True)
    for gain,color,line in [(1,"#838689",":"),(25,"#17655f","-"),(50,"#ac5c2f","--")]:
        group=[r for r in rows if r["min_net_gain"]==gain]
        label=f"{gain} issue" if gain==1 else f"{gain} issues"
        axes[0].plot([r["allowance_pct"] for r in group],
                     [100*r["actual_excess"]/r["pairs"] for r in group],
                     linestyle=line,color=color,linewidth=1.8,label=label)
    axes[0].set(xlim=(0,100),xlabel="Earlier successes allowed to be lost (%)",
                ylabel="Pairs exceeding allowance (%)",title="A   Varying the loss allowance")
    axes[0].legend(frameon=False,fontsize=8,title="Minimum gain",title_fontsize=8)
    group=[r for r in rows if r["allowance_pct"]==10]
    axes[1].plot([r["min_net_gain"] for r in group],
                 [100*r["actual_excess"]/r["pairs"] for r in group],color="#17655f",linewidth=1.8)
    for gain in (25,100,200):
        r=next(r for r in group if r["min_net_gain"]==gain)
        y=100*r["actual_excess"]/r["pairs"]
        axes[1].scatter(gain,y,s=13,color="#222a2a",zorder=3)
        axes[1].annotate(f'n={r["pairs"]}',(gain,y),xytext=(3,5),textcoords="offset points",fontsize=7.8)
    axes[1].set(xlim=(1,max(r["min_net_gain"] for r in group)),xticks=[1,100,200,297],
                xlabel="Minimum net gain (issues)",title="B   Holding the allowance at 10%")
    for ax in axes:
        ax.set_ylim(0,101); ax.set_yticks([0,25,50,75,100]); ax.spines[["top","right"]].set_visible(False)
        ax.grid(axis="y",color="#d3d9da",lw=.65);ax.set_axisbelow(True)
        ax.tick_params(labelsize=8);ax.title.set_fontsize(10);ax.xaxis.label.set_size(8.6);ax.yaxis.label.set_size(8.7)
    fig.savefig(ROOT/"thresholds.png",dpi=325,facecolor="white")
    plt.close(fig)


if __name__=="__main__":
    main()
