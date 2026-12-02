# Figure 2.5.1 -- the leaking bucket h' = -sqrt(h) (illustrative units: cm and minutes).
# Buckets that emptied at t* = 2, 4, ..., 10 all pass through (11, 0) and stay empty.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
t = np.linspace(0, 12, 481)
cols = [t]
for ts in (2, 4, 6, 8, 10):
    cols.append(np.where(t < ts, (ts - t) ** 2 / 4, 0.0))   # h = (t* - t)^2 / 4, then 0
np.savetxt(DATA / "torricelli.csv", np.c_[tuple(cols)], delimiter=",",
           header="t,e2,e4,e6,e8,e10", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.5.1", size=(6.4, 3.8))
d = read(DATA / "torricelli.csv")
for col in ("e2", "e4", "e6", "e8"):
    ax.plot(d["t"], d[col], color=TEAL, lw=1.6)
ax.plot(d["t"], d["e10"], color=TANK, lw=2.4)
ax.plot([11], [0], "o", color=ORANGE, ms=6)
ax.annotate("found it\nempty", xy=(11.1, 0.9), xytext=(11.4, 6), color=ORANGE, fontsize=8, ha="center",
            va="bottom", arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.4))
ax.set(xlim=(0, 12.5), ylim=(-1, 27), xticks=range(0, 13, 2), yticks=range(0, 26, 5),
       xlabel="time $t$ (min)", ylabel="height $h$ (cm)")
left(ax)
show(fig)
