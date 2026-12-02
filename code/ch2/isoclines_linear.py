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

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["lin_field.csv", "lin_solutions.csv"])
