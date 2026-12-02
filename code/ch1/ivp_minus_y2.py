# Figure 1.3.1 -- three initial-value problems for y' = -y^2, each on its own interval.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

a = np.linspace(-0.78, 4, 300)       # y(0) = 1  ->  y = 1/(x+1)  on (-1, oo)
b = np.linspace(-4, 0.78, 300)       # y(0) = -1 ->  y = 1/(x-1)  on (-oo, 1)
np.savetxt(DATA / "ivp_plus.csv", np.c_[a, 1 / (a + 1)], delimiter=",",
           header="x,y", comments="", fmt="%.5f")
np.savetxt(DATA / "ivp_minus.csv", np.c_[b, 1 / (b - 1)], delimiter=",",
           header="x,y", comments="", fmt="%.5f")
print("ok")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.3.1", size=(6.4, 4.4))
for v in (-1, 1):
    ax.axvline(v, color=GRAY, ls="--", lw=0.8)
for name, colour in (("ivp_plus", TEAL), ("ivp_minus", CAR)):
    d = read(DATA / f"{name}.csv")
    ax.plot(d["x"], d["y"], color=colour, lw=1.6)
ax.axhline(0, color=ORANGE, lw=2.2)
for y0, colour in ((1, TEAL), (-1, CAR), (0, ORANGE)):
    ax.plot([0], [y0], "o", color=colour)
ax.text(1.3, 0.55, "$y(0)=1$", color=TEAL, va="bottom")
ax.text(-1.3, -0.55, "$y(0)=-1$", color=CAR, ha="right", va="top")
ax.text(2.4, -0.2, "$y(0)=0$", color=ORANGE, va="top", bbox=dict(fc="white", ec="none", pad=1))
ax.set(xlim=(-4.2, 4.3), ylim=(-4.7, 4.7), xticks=[-4, -2, 0, 2, 4], yticks=[-4, -2, 2, 4])
middle(ax)
show(fig)
