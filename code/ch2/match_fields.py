# Figure 2.1.7 (exercises) -- four direction fields to match with four equations.
# The panels are numbered in a different order from the equations in the exercise.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)

panels = {1: lambda x, y: -x * y,          # bell-shaped solutions
          2: lambda x, y: x + y,           # the line y = -x - 1 is a solution
          3: lambda x, y: 1 - y,           # horizontal isoclines
          4: lambda x, y: x}               # vertical isoclines

# each panel: x and y in [-2, 2] drawn 2.9 cm wide and high; segments 0.22 cm long
p, L = 2.9 / 4, 0.22
xx, yy = np.meshgrid(np.linspace(-1.8, 1.8, 10), np.linspace(-1.8, 1.8, 10))
for k, f in panels.items():
    s = f(xx, yy)
    n = np.hypot(1, s)
    du, dv = (L / p) / n, (L / p) * s / n
    np.savetxt(DATA / f"match_{k}.csv", np.c_[(xx - du / 2).ravel(), (yy - dv / 2).ravel(),
               du.ravel(), dv.ravel()], delimiter=",", header="x,y,u,v", comments="", fmt="%.5f")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["match_1.csv", "match_2.csv", "match_3.csv", "match_4.csv"])
