# Figure 2.5.3 -- y' = (1 - y^2) cos(x y).  The lines y = 1 and y = -1 are solutions, so every
# solution that starts between them stays between them, and therefore exists for all x.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
f = lambda x, y: (1 - y**2) * np.cos(x * y)

# axes: x in [-6, 6] drawn 9.4 cm wide, y in [-1.6, 1.6] drawn 5.2 cm high
px, py, L = 9.4 / 12, 5.2 / 3.2, 0.24
xx, yy = np.meshgrid(np.arange(-5.75, 6, 0.5), np.arange(-1.5, 1.6, 0.2))
sl = f(xx, yy)
n = np.hypot(px, py * sl)
du, dv = L / n, L * sl / n
np.savetxt(DATA / "barrier_field.csv", np.c_[(xx - du / 2).ravel(), (yy - dv / 2).ravel(),
           du.ravel(), dv.ravel()], delimiter=",", header="x,y,u,v", comments="", fmt="%.5f")

xs = np.linspace(-6, 6, 601)
cols = [xs]
for y0 in (-0.9, -0.4, 0.2, 0.7, 0.97):
    right = solve_ivp(lambda x, y: [f(x, y[0])], [0, 6], [y0], rtol=1e-10, atol=1e-12,
                      dense_output=True)
    left = solve_ivp(lambda x, y: [f(x, y[0])], [0, -6], [y0], rtol=1e-10, atol=1e-12,
                     dense_output=True)
    cols.append(np.where(xs >= 0, right.sol(np.clip(xs, 0, 6))[0], left.sol(np.clip(xs, -6, 0))[0]))
np.savetxt(DATA / "barrier_solutions.csv", np.c_[tuple(cols)], delimiter=",",
           header="x,a,b,c,d,e", comments="", fmt="%.5f")
print("largest |y| reached:", max(np.abs(c).max() for c in cols[1:]))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.5.3", size=(6.4, 3.6))
field(ax, DATA / "barrier_field.csv", color="0.65")
for y in (1, -1):
    ax.axhline(y, color=ORANGE, lw=2.4)
d = read(DATA / "barrier_solutions.csv")
for col in "abcde":
    ax.plot(d["x"], d[col], color=TEAL, lw=1.6)
ax.set(xlim=(-6, 6), ylim=(-1.6, 1.6), xticks=[-6, -4, -2, 2, 4, 6], yticks=[-1, 1])
middle(ax)
show(fig)
