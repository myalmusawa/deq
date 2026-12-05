# Figure 9.4.1 -- (a) a degenerate node: the car with critical damping,
# x'' + 2 sqrt(5) x' + 5 x = 0, eigenvalue -sqrt(5) twice and the single
# eigenvector (1, -sqrt(5)) (Example 9.4.2). (b) the eigenvalues of the three
# tanks (per 1000 min) as the recirculation R grows from 0: the triple
# eigenvalue -5 splits at once, like the square root of R.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
r5 = np.sqrt(5)
A = np.array([[0, 1], [-5, -2 * r5]])
g = np.linspace(-1, 1, 11)[1:-1]
X, Y = np.meshgrid(g, g * 2.5)
u, w = A[0, 0] * X + A[0, 1] * Y, A[1, 0] * X + A[1, 1] * Y
n = np.hypot(u, w / 2.5)
n[n == 0] = 1
du, dw = 0.13 * u / n, 0.13 * w / n
np.savetxt(DATA / "critical_field.csv",
           np.c_[(X - du / 2).ravel(), (Y - dw / 2).ravel(), du.ravel(),
                 dw.ravel()], delimiter=",", header="x,y,u,v", comments="",
           fmt="%.6f")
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


def M(R, F=5.0):
    return np.array([[-(F + R), R, 0], [F + R, -(F + 2 * R), R],
                     [0, F + R, -(F + R)]])


R = np.r_[0, np.geomspace(1e-6, 2, 400)]
mu = np.array([np.sort(np.linalg.eigvals(M(r)).real) for r in R])
np.savetxt(DATA / "split.csv", np.c_[R, mu], delimiter=",",
           header="R,m1,m2,m3", comments="", fmt="%.6f")
print("R = 2:", np.round(mu[-1], 3))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("9.4.1", 1, 2, size=(9, 4))
o = read(DATA / "critical_orbits.csv")
for k in range(len(starts)):
    a.plot(o[f"x{k}"], o[f"y{k}"], color=TANK, lw=1)
a.plot([-0.5, 0.5], [r5 * 0.5, -r5 * 0.5], color=ORANGE, ls="--")
a.set(title="(a) degenerate node", xlabel="x", ylabel="v")
for j in range(3):
    b.plot(R, mu[:, j], color=TEAL, lw=1.3)
b.set(title="(b) eigenvalues x 1000", xlabel="R")
show(fig)
