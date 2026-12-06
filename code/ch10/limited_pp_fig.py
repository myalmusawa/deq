# Figure 10.1.1 -- the predator-prey model with a limited prey (Section 10.1;
# illustrative values a = 1, b = 0.002, c = 0.5, d = 0.0005, K = 3000):
# direction field, nullclines, the three equilibria, and trajectories that
# spiral into the coexistence point (1000, 333.3).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch10"
DATA.mkdir(parents=True, exist_ok=True)
a, b, c, d, K = 1, 0.002, 0.5, 0.0005, 3000


def f(t, z):
    x, y = z
    return [a * x * (1 - x / K) - b * x * y, -c * y + d * x * y]


(x0, x1), (y0, y1) = (0, 3500), (0, 1000)
X, Y = np.meshgrid(np.linspace(x0, x1, 15)[1:-1], np.linspace(y0, y1, 11)[1:-1])
U, V = f(0, (X, Y))
n = np.hypot(U / (x1 - x0), V / (y1 - y0))
n[n == 0] = 1
du, dv = 0.045 * U / n, 0.045 * V / n
np.savetxt(DATA / "lpp_field.csv", np.c_[(X - du / 2).ravel(), (Y - dv / 2).ravel(),
           du.ravel(), dv.ravel()], delimiter=",", header="x,y,u,v",
           comments="", fmt="%.4f")
starts = [(800, 300), (3400, 950), (200, 950), (3400, 60), (2000, 950),
          (60, 120), (2999, 1)]
tt = np.linspace(0, 60, 3001)
cols = []
for s0 in starts:
    s = solve_ivp(f, (0, 60), s0, t_eval=tt, rtol=1e-9, atol=1e-9)
    ok = (s.y[0] <= x1) & (s.y[1] <= y1)
    cols += [np.where(ok, s.y[0], np.nan), np.where(ok, s.y[1], np.nan)]
np.savetxt(DATA / "lpp_orbits.csv", np.column_stack(cols), delimiter=",",
           header=",".join(f"x{k},y{k}" for k in range(len(starts))),
           comments="", fmt="%.3f")
print("equilibria: (0, 0), (3000, 0), (1000, 333.3)")
print("from (800, 300): x(60) =", np.round(cols[0][-1], 2),
      " y(60) =", np.round(cols[1][-1], 2))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("10.1.1", 1, 1, size=(5.6, 4))
field(ax, DATA / "lpp_field.csv")
o = read(DATA / "lpp_orbits.csv")
for k in range(len(starts)):
    ax.plot(o[f"x{k}"], o[f"y{k}"], color=FISH, lw=1)
ax.plot([0, 3000], [500, 0], color=TEAL, ls="--")
ax.plot([1000, 1000], [0, 1000], color=ORANGE, ls="--")
ax.plot([0, 3000, 1000], [0, 0, 1000 / 3], "o", color=INK)
ax.set(xlim=(0, 3500), ylim=(0, 1000), xlabel="prey x (t)",
       ylabel="predator y (t)")
show(fig)
