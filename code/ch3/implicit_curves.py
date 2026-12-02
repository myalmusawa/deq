# Figure 3.1.1 -- the implicit solutions 3y - y^3 = x^3 + c of y' = x^2 / (1 - y^2).
# Each level curve is a graph over y: x = cbrt(3y - y^3 - c), so we sample y.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch3"
DATA.mkdir(parents=True, exist_ok=True)
ys = np.linspace(-2.4, 2.4, 961)
cols, names = [ys], ["y"]
for c in (-4, -2, 0, 2, 4):
    cols.append(np.cbrt(3 * ys - ys**3 - c))
    names.append(f"c{c + 4}")
np.savetxt(DATA / "implicit_curves.csv", np.c_[tuple(cols)], delimiter=",",
           header=",".join(names), comments="", fmt="%.5f")

# the solution through (0, 0) is the piece of c = 0 with |y| < 1
yy = np.linspace(-1, 1, 401)
np.savetxt(DATA / "implicit_solution.csv", np.c_[np.cbrt(3 * yy - yy**3), yy],
           delimiter=",", header="x,y", comments="", fmt="%.5f")
print("the solution through (0,0) lives on |x| <", round(2 ** (1 / 3), 4))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("3.1.1", size=(5.6, 5))
for y in (1, -1):
    ax.axhline(y, color=ORANGE, ls="--", lw=1, alpha=0.7)
cur = read(DATA / "implicit_curves.csv")
for col in ("c0", "c2", "c4", "c6", "c8"):
    ax.plot(cur[col], cur["y"], color="0.6", lw=1)
sol = read(DATA / "implicit_solution.csv")
ax.plot(sol["x"], sol["y"], color=TEAL, lw=2.4)
ax.plot([0], [0], "o", color=TEAL, ms=5)
for p in ((1.26, 1), (-1.26, -1)):
    ax.plot(*p, "o", mfc="white", mec=TEAL, mew=1.3, ms=6)
ax.set(xlim=(-2.3, 2.3), ylim=(-2.4, 2.4), xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2])
middle(ax)
show(fig)
