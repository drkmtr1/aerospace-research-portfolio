"""Regenerate portfolio charts from the published counts and measured sweep.

Run: python examples/plot_results.py
Requires numpy and matplotlib. The three pass-rate panels summarize reported
upstream PR results. The batman CSVs are directly measured at the pinned heads.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter, FormatStrFormatter

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
INK, MUTED, OLD, NEW, GRID = "#15324a", "#577084", "#ad4e24", "#007e78", "#dbe4ea"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": MUTED, "ytick.color": INK})

def panel(title, subtitle, height=3.0):
    fig, ax = plt.subplots(figsize=(9.0,height))
    fig.patch.set_facecolor("white")
    fig.text(.055,.90,title,fontsize=17,fontweight="bold")
    fig.text(.055,.80,subtitle,fontsize=10,color=MUTED)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_axisbelow(True)
    return fig,ax

def counts():
    with (ASSETS/"verification-counts.csv").open() as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        base, revised, total = (int(row[k]) for k in
                                ["baseline_passed","revised_passed","total"])
        fig, ax = panel(row["project"]+" | targeted reference checks", row["criterion"])
        fig.subplots_adjust(left=.19,right=.82,top=.71,bottom=.23)
        for y,num,color in [(1,base,OLD),(0,revised,NEW)]:
            value=num/total
            ax.barh(y,1,height=.50,color="#edf2f5")
            ax.barh(y,value,height=.50,color=color)
            ax.text(min(value+0.015,1.015),y,f"{num:,} / {total:,}",va="center",
                    ha="left",fontsize=11,fontweight="bold",clip_on=False)
        ax.set(yticks=[1,0],yticklabels=["Baseline","Revised"],xlim=(0,1.00))
        ax.set_xticks([0,.25,.5,.75,1])
        ax.xaxis.set_major_formatter(PercentFormatter(xmax=1,decimals=0))
        ax.xaxis.grid(True,color=GRID)
        ax.tick_params(length=0,pad=7)
        fig.text(.055,.055,"Source: upstream PR verification report  |  targeted sample, not an operational failure rate",
                 fontsize=9,color=MUTED)
        name=row["project"].lower().replace(" ","-")
        fig.savefig(ASSETS/(name+"-verification.png"),dpi=135,facecolor="white")
        plt.close(fig)

def light_curve():
    x,b,reference = np.loadtxt(ASSETS/"batman-baseline.csv",delimiter=",",skiprows=1).T
    xs,s,ref_s = np.loadtxt(ASSETS/"batman-revised.csv",delimiter=",",skiprows=1).T
    assert np.array_equal(x,xs) and np.array_equal(reference,ref_s)
    fig,ax=panel("batman | the missing radius sensitivity",
                 "Public transit API at conjunction  •  601 synthetic radius ratios",height=4.8)
    fig.subplots_adjust(left=.13,right=.94,top=.72,bottom=.23)
    ax.axvspan(.499,.501,color="#edf2f5",lw=0)
    ax.grid(axis="y",color=GRID)
    ax.plot(x,b,color=OLD,lw=2.6,label="Upstream baseline")
    ax.plot(x,reference,color=NEW,lw=1.9,label="Analytic reference")
    ax.scatter(x[::20],s[::20],facecolor="white",edgecolor=NEW,s=20,lw=1.1,zorder=4,
               label="Revised (every 20th point)")
    ax.annotate("",xy=(.5009,.75),xytext=(.5009,1-.5009**2),
                arrowprops={"arrowstyle":"<->","color":INK,"lw":1.4})
    ax.text(.50083,.74966,"900.81 ppm",ha="right",va="center",weight="bold",fontsize=11)
    ax.set_xlim(.49849,.50151)
    ax.xaxis.set_major_formatter(FormatStrFormatter("%.4f"))
    ax.yaxis.set_major_formatter(FormatStrFormatter("%.4f"))
    ax.set_xlabel("Planet-to-star radius ratio",labelpad=8)
    ax.set_ylabel("Normalized stellar flux",labelpad=8)
    ax.tick_params(length=0)
    fig.legend(loc="lower center",ncol=3,frameon=False,fontsize=10,bbox_to_anchor=(.52,.01))
    fig.savefig(ASSETS/"batman-radius-sweep.png",dpi=135,facecolor="white")
    plt.close(fig)

if __name__ == "__main__":
    counts()
    light_curve()
