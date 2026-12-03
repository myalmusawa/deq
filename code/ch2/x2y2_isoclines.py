# Figure 2.1.1 -- isoclines of y' = x^2 + y^2 (circles x^2 + y^2 = c) and short
# segments of slope c drawn on each of them, as one would do by hand.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)

# axes: x and y in [-2.3, 2.3] drawn 5.4 cm wide and high; segments 0.30 cm long
p, L = 5.4 / 4.6, 0.30

# (step, offset) in degrees for each circle: fewer segments on the small circle, and
# none at 45 degrees, where the book writes the slope on the circle
LAYOUT = {0.5: (90, 0), 1.0: (30, 0), 1.5: (22.5, 11.25), 2.0: (22.5, 11.25)}
rows = [(0.0, 0.0, 0.0)]                       # the origin: slope 0
for r, (step, off) in LAYOUT.items():
    c = r**2                                   # slope on the circle of radius r
    for a in np.deg2rad(np.arange(0, 360, step) + off):
        rows.append((r * np.cos(a), r * np.sin(a), c))
rows = np.array(rows)
x, y, s = rows.T
n = np.hypot(1, s)
du, dv = (L / p) / n, (L / p) * s / n
np.savetxt(DATA / "x2y2_isoclines.csv", np.c_[x - du / 2, y - dv / 2, du, dv],
           delimiter=",", header="x,y,u,v", comments="", fmt="%.5f")
print("segments:", len(rows))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.1.1", size=(5, 5))
th = np.linspace(0, 2 * np.pi, 200)
for r, label in ((0.5, "1/4"), (1, "1"), (1.5, "9/4"), (2, "4")):
    ax.plot(r * np.cos(th), r * np.sin(th), color=TEAL, ls="--", lw=1, alpha=0.8)
    ax.text(0.7071 * r, 0.7071 * r, f"${label}$", color=TEAL, fontsize=8, ha="center", va="center",
            bbox=dict(fc="white", ec="none", pad=0.5))
field(ax, DATA / "x2y2_isoclines.csv", color=INK, lw=1.1)
ax.axhline(0, color="0.7", lw=0.6); ax.axvline(0, color="0.7", lw=0.6)
ax.set(xlim=(-2.3, 2.3), ylim=(-2.3, 2.3), xticks=[-2, -1, 0, 1, 2], yticks=[-2, -1, 0, 1, 2],
       aspect="equal", xlabel="x", ylabel="y")
left(ax)
show(fig)
