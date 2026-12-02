# Figure 2.1.1 -- isoclines of y' = x^2 + y^2 (circles x^2 + y^2 = c) and short
# segments of slope c drawn on each of them, as one would do by hand.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)

# axes: x and y in [-2.3, 2.3] drawn 5.4 cm wide and high; segments 0.34 cm long
p, L = 5.4 / 4.6, 0.34

rows = [(0.0, 0.0, 0.0)]                       # the origin: slope 0
for r in (0.5, 1.0, 1.5, 2.0):
    c = r**2                                   # slope on the circle of radius r
    step = 30 if r < 1.2 else 22.5             # more segments on the larger circles
    for a in np.deg2rad(np.arange(0, 360, step) + (0 if r < 1.2 else step / 2)):
        rows.append((r * np.cos(a), r * np.sin(a), c))
rows = np.array(rows)
x, y, s = rows.T
n = np.hypot(1, s)
du, dv = (L / p) / n, (L / p) * s / n
np.savetxt(DATA / "x2y2_isoclines.csv", np.c_[x - du / 2, y - dv / 2, du, dv],
           delimiter=",", header="x,y,u,v", comments="", fmt="%.5f")
print("segments:", len(rows))

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["x2y2_isoclines.csv"])
