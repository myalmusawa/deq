# Figure 2.1.2 -- Example 2.1.1: y' = 2x - y.  Isoclines are the parallel lines
# y = 2x - c; the one with c = 2 is itself a solution, y = 2x - 2.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
f = lambda x, y: 2 * x - y

# axes: x in [-1, 4] drawn 7.4 cm wide, y in [-4, 7] drawn 4.4 cm high
px, py, L = 7.4 / 5, 4.4 / 11, 0.28
xx, yy = np.meshgrid(np.arange(-0.75, 4, 0.5), np.arange(-3.5, 7, 0.75))
s = f(xx, yy)
n = np.hypot(px, py * s)
du, dv = L / n, L * s / n
np.savetxt(DATA / "lin_field.csv", np.c_[(xx - du / 2).ravel(), (yy - dv / 2).ravel(),
           du.ravel(), dv.ravel()], delimiter=",", header="x,y,u,v", comments="", fmt="%.5f")

# solution curves y = 2x - 2 + C e^{-x}
x = np.linspace(-1, 4, 201)
cols = [x] + [2 * x - 2 + C * np.exp(-x) for C in (-2, -0.6, 0.6, 2, 3.5)]
np.savetxt(DATA / "lin_solutions.csv", np.c_[tuple(cols)], delimiter=",",
           header="x,a,b,c,d,e", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.1.2", size=(6.4, 4))
field(ax, DATA / "lin_field.csv")
xs = np.array([-1, 4])
for c in (0, 1, 3, 4):
    ax.plot(xs, 2 * xs - c, color=TEAL, ls="--", lw=1, alpha=0.6)
sol = read(DATA / "lin_solutions.csv")
for col in "abcde":
    ax.plot(sol["x"], sol[col], color=COFFEE, lw=1.6, alpha=0.8)
ax.plot(xs, 2 * xs - 2, color=ORANGE, lw=2.4)
for x0, y0, text in ((3.62, 6.85, "$c=0$"), (3.85, 4.2, "$c=3$")):
    ax.text(x0, y0, text, color=TEAL, fontsize=8, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=0.5))
ax.text(2.62, 2.55, "$y=2x-2$", color=ORANGE, fontsize=8, va="center", bbox=dict(fc="white", ec="none", pad=0.5))
ax.set(xlim=(-1, 4), ylim=(-4, 7), xticks=[1, 2, 3, 4], yticks=[-2, 2, 4, 6])
middle(ax)
show(fig)
