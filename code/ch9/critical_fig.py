# Figure 9.4.1 -- a degenerate node: the car with critical damping,
# x'' + 2 sqrt(5) x' + 5 x = 0, eigenvalue -sqrt(5) twice and the single
# eigenvector (1, -sqrt(5)) (Example 9.4.2).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
r5 = np.sqrt(5)
A = np.array([[0, 1], [-5, -2 * r5]])
print("eigenvalues", np.linalg.eigvals(A))
g = np.linspace(-1, 1, 11)[1:-1]
X, Y = np.meshgrid(g, g * 2.5)
u, w = Y, -5 * X - 2 * r5 * Y
n = np.hypot(u, w / 2.5)
n[n == 0] = 1
du, dw = 0.13 * u / n, 0.13 * w / n
np.savetxt(DATA / "critical_field.csv", np.c_[(X - du / 2).ravel(),
           (Y - dw / 2).ravel(), du.ravel(), dw.ravel()], delimiter=",",
           header="x,y,u,v", comments="", fmt="%.6f")
starts = [(1, 0), (-1, 0), (0.5, 2.5), (-0.5, -2.5), (1, 2.5), (-1, -2.5),
          (0, 2.5), (0, -2.5), (1, -1), (-1, 1)]
tt = np.linspace(0, 8, 1601)
cols = []
for s0 in starts:
    s = solve_ivp(lambda t, z: A @ z, (0, 8), s0, t_eval=tt, rtol=1e-10,
                  atol=1e-12)
    ok = (np.abs(s.y[0]) <= 1) & (np.abs(s.y[1]) <= 2.5)
    cols += [np.where(ok, s.y[0], np.nan), np.where(ok, s.y[1], np.nan)]
np.savetxt(DATA / "critical_orbits.csv", np.column_stack(cols), delimiter=",",
           header=",".join(f"x{k},y{k}" for k in range(len(starts))),
           comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.4.1", 1, 1, size=(4.2, 4.2))
o = read(DATA / "critical_orbits.csv")
for k in range(len(starts)):
    a.plot(o[f"x{k}"], o[f"y{k}"], color=TANK, lw=1)
a.plot([-0.5, 0.5], [r5 * 0.5, -r5 * 0.5], color=ORANGE, ls="--")
a.set(xlabel="x", ylabel="v")
show(fig)
