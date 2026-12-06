# Figure 9.2.2 -- a stable node: the two layers of the lake after a spill,
# c1 surface and c2 bottom (V = 19.4 million m^3 each, flood F = 1.33 and
# exchange q = 1 million m^3 a day; q is illustrative), clean water entering
# the bottom (Example 9.2.5). The slow eigenvector is drawn dashed.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
V, F, q = 19.4, 1.33, 1.0
A = np.array([[-(F + q), F + q], [q, -(F + q)]]) / V
lam, P = np.linalg.eig(A)
print("eigenvalues a day", np.round(lam.real, 4), " slopes", np.round((P[1] / P[0]).real, 4))
X, Y = np.meshgrid(np.linspace(0, 1, 11)[1:-1], np.linspace(0, 1, 11)[1:-1])
u, w = A[0, 0] * X + A[0, 1] * Y, A[1, 0] * X + A[1, 1] * Y
n = np.hypot(u, w)
n[n == 0] = 1
du, dw = 0.07 * u / n, 0.07 * w / n
np.savetxt(DATA / "lake_field.csv", np.c_[(X - du / 2).ravel(),
           (Y - dw / 2).ravel(), du.ravel(), dw.ravel()], delimiter=",",
           header="x,y,u,v", comments="", fmt="%.6f")
starts = [(1, 0), (1, 0.3), (1, 0.7), (1, 1), (0.6, 1), (0.2, 1), (0, 1),
          (0.45, 1), (1, 0.15)]
tt = np.linspace(0, 80, 801)
cols = []
for s0 in starts:
    s = solve_ivp(lambda t, z: A @ z, (0, 80), s0, t_eval=tt, rtol=1e-10,
                  atol=1e-12)
    cols += [s.y[0], s.y[1]]
np.savetxt(DATA / "lake_orbits.csv", np.column_stack(cols), delimiter=",",
           header=",".join(f"x{k},y{k}" for k in range(len(starts))),
           comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.2.2", 1, 1, size=(4.2, 4.2))
o = read(DATA / "lake_orbits.csv")
for k in range(len(starts)):
    a.plot(o[f"x{k}"], o[f"y{k}"], color=TANK, lw=1)
a.plot([0, 1], [0, 0.6551], color=ORANGE, ls="--")
a.set(xlabel="c1 (surface)", ylabel="c2 (bottom)", xlim=(0, 1), ylim=(0, 1))
show(fig)
