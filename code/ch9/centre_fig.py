# Figure 9.3.1 -- a centre: x' = x - 2y, y' = x - y, eigenvalues +-i and the
# eigenvector (2, 1 - i), so a = (2, 1) and b = (0, -1) (Example 9.3.2).
# Three ellipses, and the arrows r a and r b for the middle one.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
A = np.array([[1.0, -2.0], [1.0, -1.0]])
print("eigenvalues", np.linalg.eigvals(A))
g = np.linspace(-1, 1, 11)[1:-1]
X, Y = np.meshgrid(g, g)
u, w = X - 2 * Y, X - Y
n = np.hypot(u, w)
n[n == 0] = 1
du, dw = 0.13 * u / n, 0.13 * w / n
np.savetxt(DATA / "centre_field.csv", np.c_[(X - du / 2).ravel(),
           (Y - dw / 2).ravel(), du.ravel(), dw.ravel()], delimiter=",",
           header="x,y,u,v", comments="", fmt="%.6f")
tt = np.linspace(0, 2 * np.pi, 1201)
starts = [(0.2, 0), (0.4, 0), (0.6, 0)]
cols = []
for s0 in starts:
    s = solve_ivp(lambda t, z: A @ z, (0, 2 * np.pi), s0, t_eval=tt,
                  rtol=1e-10, atol=1e-12)
    cols += [s.y[0], s.y[1]]
np.savetxt(DATA / "centre_orbits.csv", np.column_stack(cols), delimiter=",",
           header=",".join(f"x{k},y{k}" for k in range(3)), comments="",
           fmt="%.6f")
r = 0.4 / np.sqrt(2)                 # the middle ellipse passes r a and r b
print("r =", round(r, 4), " r a =", np.round(r * np.array([2, 1]), 3))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.3.1", 1, 1, size=(4.2, 4.2))
o = read(DATA / "centre_orbits.csv")
for k in range(3):
    a.plot(o[f"x{k}"], o[f"y{k}"], color=TANK, lw=1)
a.set(xlim=(-1, 1), ylim=(-1, 1), aspect="equal", xlabel="x", ylabel="y")
show(fig)
