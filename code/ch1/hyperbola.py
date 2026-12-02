# Figure 1.2.3 -- the relation x^2 - y^2 = 1 and the explicit solutions it contains.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

right = np.linspace(1, 3, 301)                 # branch x >= 1
left = -right[::-1]                            # branch x <= -1
x = np.r_[left, np.nan, right]                 # nan separates the two branches
upper = np.sqrt(x**2 - 1)                      # y = +sqrt(x^2 - 1)
lower = -upper                                 # y = -sqrt(x^2 - 1)

np.savetxt(DATA / "hyperbola.csv", np.c_[x, upper, lower], delimiter=",",
           header="x,upper,lower", comments="", fmt="%.5f")
print(len(x), "points")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.2.3", 1, 2, size=(8.6, 3.8))
for branch in (upper, lower):
    ax[0].plot(x, branch, color=TEAL, lw=1.6)
    ax[1].plot(x, branch, color="0.75", lw=0.8)
ax[0].set_title("(a) the relation $x^2-y^2=1$", fontsize=10, y=-0.2)
ax[1].plot(right, np.sqrt(right**2 - 1), color=ORANGE, lw=2.6)
ax[1].plot([1], [0], "o", mfc="white", mec=ORANGE, mew=1.5, ms=6)
ax[1].set_title("(b) the solution $y=\\sqrt{x^2-1}$ on $(1,\\infty)$", fontsize=10, y=-0.2)
for a in ax:
    a.set(xlim=(-3.3, 3.4), ylim=(-3.2, 3.3), xticks=[-1, 1], yticks=[-2, 2])
    middle(a)
show(fig)
