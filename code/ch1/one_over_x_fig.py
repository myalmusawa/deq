# Figure 1.2.2 -- the formula y = 1/x: (a) as a function, with domain x != 0;
# (b) as a solution of y' = -y^2 on the interval (0, oo).
# "nan" breaks the curve at the vertical asymptote x = 0.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)
YMAX = 4.6                             # clip the curve near the asymptote

x = np.linspace(-4, 4, 801)
with np.errstate(divide="ignore"):
    y = 1 / x
y[np.abs(y) > YMAX] = np.nan           # break the line instead of joining branches
np.savetxt(DATA / "one_over_x.csv", np.c_[x, y], delimiter=",",
           header="x,y", comments="", fmt="%.5f")
dy = np.gradient(y, x)
ok = np.isfinite(dy) & (x > 0.5)
print(f"on (0, oo): largest |y' + y^2| = {np.abs(dy + y**2)[ok].max():.1e}"
      " (numerical derivative)")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.2.2", 1, 2, size=(8.6, 3.8))
ax[0].plot(x, y, color=TEAL, lw=1.6)
ax[0].set_title("(a) the function $y=1/x$, domain $x\\neq0$", fontsize=10, y=-0.2)
ax[1].plot(x, y, color="0.75", lw=0.8)
right = x > 0
ax[1].plot(x[right], y[right], color=TEAL, lw=2.6)
ax[1].set_title("(b) the solution $y=1/x$ on $(0,\\infty)$", fontsize=10, y=-0.2)
for a in ax:
    a.set(xlim=(-4.2, 4.3), ylim=(-4.7, 4.7), xticks=[-2, 2], yticks=[-2, 2])
    middle(a)
show(fig)
