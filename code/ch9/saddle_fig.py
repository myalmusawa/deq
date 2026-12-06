# Figure 9.2.1 -- a saddle: the pendulum near the top, phi'' = (g/l) phi with
# g/l = 9.81 (Example 9.2.4). Trajectories, the direction field, and the two
# eigenvector lines omega = +-3.13 phi.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
w2 = 9.81
A = np.array([[0, 1], [w2, 0]])
lam, P = np.linalg.eig(A)
print("eigenvalues", np.round(lam.real, 4), " slopes", np.round((P[1] / P[0]).real, 4))
(x0, x1), (y0, y1) = (-0.25, 0.25), (-0.9, 0.9)
X, Y = np.meshgrid(np.linspace(x0, x1, 11)[1:-1], np.linspace(y0, y1, 11)[1:-1])
u, w = Y, w2 * X
n = np.hypot(u / (x1 - x0), w / (y1 - y0))
n[n == 0] = 1
du, dw = 0.07 * u / n, 0.07 * w / n
np.savetxt(DATA / "pend_field.csv", np.c_[(X - du / 2).ravel(),
           (Y - dw / 2).ravel(), du.ravel(), dw.ravel()], delimiter=",",
           header="x,y,u,v", comments="", fmt="%.6f")
r = np.sqrt(w2)
starts = [(0.25, -0.2), (0.25, -0.5), (0.25, -0.9), (-0.25, 0.2),
          (-0.25, 0.5), (-0.25, 0.9), (0.1, -0.9), (-0.1, 0.9),
          (0.25, -r * 0.25 * 1.02), (-0.25, r * 0.25 * 1.02),
          (0.25, -r * 0.25 * 0.98), (-0.25, r * 0.25 * 0.98)]
tt = np.linspace(0, 3, 801)
cols = []
for s0 in starts:
    s = solve_ivp(lambda t, z: A @ z, (0, 3), s0, t_eval=tt, rtol=1e-10,
                  atol=1e-12)
    ok = (s.y[0] >= x0) & (s.y[0] <= x1) & (s.y[1] >= y0) & (s.y[1] <= y1)
    cols += [np.where(ok, s.y[0], np.nan), np.where(ok, s.y[1], np.nan)]
np.savetxt(DATA / "pend_orbits.csv", np.column_stack(cols), delimiter=",",
           header=",".join(f"x{k},y{k}" for k in range(len(starts))),
           comments="", fmt="%.6f")
print("to stop at the top from phi = 0.1: omega0 =", round(-r * 0.1, 3))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.2.1", 1, 1, size=(4.2, 4.2))
o = read(DATA / "pend_orbits.csv")
for k in range(len(starts)):
    a.plot(o[f"x{k}"], o[f"y{k}"], color=TANK, lw=1)
a.plot([-0.25, 0.25], [-r * 0.25, r * 0.25], color=ORANGE, ls="--")
a.plot([-0.25, 0.25], [r * 0.25, -r * 0.25], color=TEAL, ls="--")
a.set(xlabel="phi", ylabel="omega")
show(fig)
