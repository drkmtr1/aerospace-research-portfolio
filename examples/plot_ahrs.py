"""Render empirical CDFs of the paired 180 degree TRIAD test with the portfolio palette."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, NullLocator
import numpy as np
assets = Path(__file__).resolve().parents[1] / "assets"
ink, muted, old, new, grid = "#15324a", "#577084", "#ad4e24", "#007e78", "#dbe4ea"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": ink,
                     "axes.labelcolor": ink, "xtick.color": muted, "ytick.color": ink})
fig = plt.figure(figsize=(10, 5.35), facecolor="white")
fig.text(.055, .911, "TRIAD   /   Recovering a 180° rotation", fontsize=19, fontweight="bold")
fig.text(.055, .847, "1,024 synthetic axes  ·  float32 observations and float64 references  ·  lower angular error is better",
         fontsize=10.5, color=muted)
ax = fig.add_axes([.115,.223,.833,.505])
for spine in ax.spines.values():
    spine.set_visible(False)
ax.set_xscale("log")
ax.set_xlim(1e-10,10)
ax.set_ylim(-.025,1.05)
ax.set_xticks(10.**np.arange(-10,2))
ax.xaxis.set_minor_locator(NullLocator())
ax.set_yticks([0,.25,.5,.75,1])
ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.tick_params(axis="both", length=0, pad=6)
ax.grid(axis="y",color=grid,lw=.9)
ax.axvspan(1e-10,1e-6,color="#eff8f6",zorder=-2)
ax.axvline(1e-6,ls=(0,(3,3)),color=muted,lw=1.4)
ax.text(1.6e-6,.905,"1 µrad tolerance",color=muted,fontsize=10)
ax.set_xlabel("Angular error (radians, logarithmic scale)",labelpad=7)
ax.set_ylabel("Share at or below error",labelpad=8)
paired = None
for k,color in [('baseline',old),('revised',new)]:
    rows=np.loadtxt(assets/f"ahrs-{k}.csv",delimiter=",",skiprows=1)
    assert rows.shape == (1024,6) and np.isfinite(rows).all()
    if paired is not None:
        assert np.array_equal(paired, rows[:,:4])
    paired=rows[:,:4]
    assert np.array_equal(rows[:,5],rows[:,4]<=1e-6)
    x=np.sort(rows[:,4])
    count=int(rows[:,5].sum())
    assert count==(16 if k=='baseline' else 1024)
    print(k,count,len(x),x.min(),np.median(x),x.max())
    ax.step(np.r_[1e-10,x,10.],np.r_[0,np.arange(1,1025)/1024,1.],where='post',c=color,lw=2.6)
    ax.scatter(1.e-6,count/1024,marker="o",color=color,edgecolor="white",s=60,zorder=6)
    left=.115 if k=='revised' else .57
    fig.text(left,.765, f"{k.capitalize()}    {count:,} / 1,024 within tolerance",fontsize=11.5,
             color=color,fontweight="bold")
fig.text(.055,.038,"Reference from the generating axis, allowing either quaternion sign. Targeted stress test only.",
         color=muted,fontsize=10)
fig.savefig(assets/"ahrs-triad.png",dpi=175)
