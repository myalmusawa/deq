# Figures 1.2.1 and 1.2.2 -- members of the family y = 1/(x + c) of y' = -y^2.
# Each column is one member; "nan" breaks the curve at its vertical asymptote x = -c.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

C_VALUES = [-2, 0, 2]                  # change these to draw other members
YMAX = 4.6                             # clip the curves near the asymptote

x = np.linspace(-4, 4, 801)
cols = []
for c in C_VALUES:
    with np.errstate(divide="ignore"):
        y = 1 / (x + c)
    y[np.abs(y) > YMAX] = np.nan       # break the line instead of joining branches
    cols.append(y)

header = "x," + ",".join(f"c{c}".replace("-", "m") for c in C_VALUES)
np.savetxt(DATA / "minus_y2_family.csv", np.c_[x, *cols], delimiter=",",
           header=header, comments="", fmt="%.5f")
print(header)

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
d = read(DATA / "minus_y2_family.csv")
# Figure 1.2.1: three members of the family and the solution y = 0
fig, ax = figure("1.2.1", size=(6.4, 4.4))
for col, colour in (("cm2", BLUE), ("c0", TEAL), ("c2", CAR)):
    ax.plot(d["x"], d[col], color=colour, lw=1.6)
ax.axhline(0, color=ORANGE, lw=2.4)
for a in (-2, 2):
    ax.axvline(a, color=GRAY, ls="--", lw=0.8)
ax.text(3.1, 2.7, "$c=-2$", color=BLUE)
ax.text(0.75, 3.9, "$c=0$", color=TEAL)
ax.text(-2.7, -3.7, "$c=2$", color=CAR, ha="right")
ax.text(4.25, -0.2, "$y=0$", color=ORANGE, ha="right", va="top")
ax.set(xlim=(-4.2, 4.3), ylim=(-4.7, 4.7), xticks=[-4, -2, 0, 2, 4], yticks=[-4, -2, 2, 4])
middle(ax)
show(fig)

# Figure 1.2.2: (a) the function y = 1/x; (b) the solution y = 1/x on (0, oo)
fig, ax = figure("1.2.2", 1, 2, size=(8.6, 3.8))
ax[0].plot(d["x"], d["c0"], color=TEAL, lw=1.6)
ax[0].set_title("(a) the function $y=1/x$, domain $x\\neq0$", fontsize=10, y=-0.2)
ax[1].plot(d["x"], d["c0"], color="0.75", lw=0.8)
right = d["x"] > 0
ax[1].plot(d["x"][right], d["c0"][right], color=TEAL, lw=2.6)
ax[1].set_title("(b) the solution $y=1/x$ on $(0,\\infty)$", fontsize=10, y=-0.2)
for a in ax:
    a.set(xlim=(-4.2, 4.3), ylim=(-4.7, 4.7), xticks=[-2, 2], yticks=[-2, 2])
    middle(a)
show(fig)
