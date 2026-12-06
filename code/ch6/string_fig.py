# Figure 6.6.2 -- Green's function of the taut string -u'' = f,
# u(0) = u(1) = 0, for point loads at s = 0.2, 0.5, 0.8, and the shape under
# the uniform load (Example 6.6.3).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch6"
DATA.mkdir(parents=True, exist_ok=True)

x = np.linspace(0, 1, 201)
G = lambda x, s: np.where(x <= s, x * (1 - s), s * (1 - x))
rows = [x] + [G(x, s) for s in (0.2, 0.5, 0.8)] + [x * (1 - x) / 2]
np.savetxt(DATA / "green_string.csv", np.c_[rows].T, delimiter=",",
           header="x,s02,s05,s08,uniform", comments="", fmt="%.5f")
print("string: G(s, s) = s(1 - s), largest at s = 0.5: 0.25; "
      "uniform load peak 0.125")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b = figure("6.6.2", 1, 1, size=(5.5, 3.4))
for r, col in zip(rows[1:4], (TANK, ORANGE, GRAY)):
    b.plot(x, -r, color=col, lw=1.4)
b.plot(x, -rows[4], color="k", lw=1, ls="--", label="uniform load")
b.set(xlabel="x", ylabel="-u (string hangs down)", xlim=(0, 1))
b.legend(fontsize=8, frameon=False)
left(b)
show(fig)
