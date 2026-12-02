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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.1.7", 2, 2, size=(6.4, 6.4))
for k, a in zip(panels, ax.flat):
    field(a, DATA / f"match_{k}.csv", color=INK, lw=1)
    a.set(xlim=(-2, 2), ylim=(-2, 2), xticks=[-1, 1], yticks=[-1, 1], aspect="equal")
    a.set_title(f"({k})", fontsize=10, fontweight="bold")
    middle(a)
show(fig)
