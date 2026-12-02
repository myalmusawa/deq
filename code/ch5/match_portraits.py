# Figure 5.2.4 (exercises) -- four vector fields near the origin, to match with
# four linear systems. The panels are in a different order from the systems.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

panels = {"a": lambda x, y: (x, -y),                    # saddle
          "b": lambda x, y: (-0.5 * x + y, -x - 0.5 * y),   # spiral in
          "c": lambda x, y: (y, -x),                    # circles
          "d": lambda x, y: (-x, -2 * y)}               # straight in

# each panel: x and y in [-2, 2] drawn 2.9 cm wide and high; arrows 0.24 cm long
p, L = 2.9 / 4, 0.24
xx, yy = np.meshgrid(np.linspace(-1.8, 1.8, 10), np.linspace(-1.8, 1.8, 10))
for k, F in panels.items():
    f, g = F(xx, yy)
    n = np.hypot(f, g)
    n[n == 0] = 1
    du, dv = (L / p) * f / n, (L / p) * g / n
    np.savetxt(DATA / f"portrait_{k}.csv",
               np.c_[(xx - du / 2).ravel(), (yy - dv / 2).ravel(), du.ravel(), dv.ravel()],
               delimiter=",", header="x,y,u,v", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.2.4", 2, 2, size=(6.4, 6.4))
for k, a in zip(panels, ax.flat):
    d = read(DATA / f"portrait_{k}.csv")
    a.quiver(d["x"], d["y"], d["u"], d["v"], angles="xy", scale_units="xy", scale=1,
             color=INK, width=0.006)
    a.set(xlim=(-2, 2), ylim=(-2, 2), xticks=[-1, 1], yticks=[-1, 1], aspect="equal",
          xticklabels=[], yticklabels=[])
    a.set_title(f"({k})", fontsize=10, fontweight="bold")
    middle(a)
show(fig)
