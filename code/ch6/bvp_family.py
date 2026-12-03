# Figure 6.1.1 -- y'' + y = 0 with y(0) = 0 (Example 6.1.6): the solutions are
# y = c sin t. All of them return to 0 at t = pi, none reaches (pi, 1), and
# exactly one passes through (pi/2, 1).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch6"
DATA.mkdir(parents=True, exist_ok=True)

t = np.linspace(0, 3.6, 361)
cs = [-1.0, -0.5, 0.5, 1.0, 1.5]
cols = [c * np.sin(t) for c in cs]
for b, B in ((np.pi, 0.0), (np.pi, 1.0), (np.pi / 2, 1.0)):
    hits = [c for c in cs if abs(c * np.sin(b) - B) < 1e-12]
    print(f"y({b:.4f}) = {B}: members of the family through it: {hits}")
print("determinant D = sin(b) for b = pi, pi/2:", round(np.sin(np.pi), 12),
      np.sin(np.pi / 2))
names = ",".join(["t"] + [f"c{i}" for i in range(len(cs))])
np.savetxt(DATA / "bvp_family.csv", np.c_[t, *cols], delimiter=",", header=names,
           comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("6.1.1", 1, 1, size=(6.4, 3.6))
for c, y in zip(cs, cols):
    ax.plot(t, y, color=TEAL if c != 1 else ORANGE, lw=1.8 if c == 1 else 1.2,
            label=f"c = {c}")
ax.plot([np.pi], [0], "o", color=INK, ms=5)
ax.plot([np.pi], [1], "o", mfc="white", mec=INK, ms=6)
ax.plot([np.pi / 2], [1], "o", color=ORANGE, ms=5)
ax.axhline(0, color=GRAY, lw=0.6)
ax.set(xlim=(0, 3.6), ylim=(-1.2, 1.7), xlabel="$t$", ylabel="$y$")
ax.legend(fontsize=7, frameon=False, ncol=2)
left(ax)
show(fig)
