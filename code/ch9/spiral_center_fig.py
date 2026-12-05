# Figure 9.3.1 -- (a) an unstable spiral point: X' = X - Y, Y' = X + Y, whose
# trajectories are the logarithmic spirals rho = C e^theta of Example 3.4
# (Example 9.3.3); (b) a centre: x' = x - 2y, y' = x - y, eigenvalues +-i and
# eigenvector (2, 1 - i), so a = (2, 1) and b = (0, -1) (Example 9.3.2).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
spiral = np.array([[1.0, -1.0], [1.0, 1.0]])
centre = np.array([[1.0, -2.0], [1.0, -1.0]])


def field(name, A, lo, hi, arrow):
    g = np.linspace(lo, hi, 11)[1:-1]
    X, Y = np.meshgrid(g, g)
    u, w = A[0, 0] * X + A[0, 1] * Y, A[1, 0] * X + A[1, 1] * Y
    n = np.hypot(u, w)
    n[n == 0] = 1
    du, dw = arrow * u / n, arrow * w / n
    np.savetxt(DATA / f"{name}_field.csv",
               np.c_[(X - du / 2).ravel(), (Y - dw / 2).ravel(), du.ravel(),
                     dw.ravel()], delimiter=",", header="x,y,u,v",
               comments="", fmt="%.6f")


def orbits(name, A, starts, t0, t1, lim):
    tt = np.linspace(t0, t1, 1201)
    cols = []
    for s0 in starts:
        s = solve_ivp(lambda t, z: A @ z, (t0, t1), s0, t_eval=tt,
                      rtol=1e-10, atol=1e-12)
        ok = (np.abs(s.y[0]) <= lim) & (np.abs(s.y[1]) <= lim)
        cols += [np.where(ok, s.y[0], np.nan), np.where(ok, s.y[1], np.nan)]
    names = ",".join(f"x{k},y{k}" for k in range(len(starts)))
    np.savetxt(DATA / f"{name}_orbits.csv", np.column_stack(cols),
               delimiter=",", header=names, comments="", fmt="%.6f")


field("spiral", spiral, -1, 1, 0.13)
th = np.radians([0, 120, 240])
orbits("spiral", spiral, [(0.004 * np.cos(a), 0.004 * np.sin(a)) for a in th],
       0, 6.0, 1.0)
field("centre", centre, -1, 1, 0.13)
orbits("centre", centre, [(0.2, 0), (0.4, 0), (0.6, 0)], 0, 2 * np.pi, 1.0)
print("spiral: one turn multiplies the distance by e^(2 pi) =",
      round(np.exp(2 * np.pi), 1))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("9.3.1", 1, 2, size=(9, 4))
for ax, name, lab in ((a, "spiral", "(a) unstable spiral point"),
                      (b, "centre", "(b) centre")):
    o = read(DATA / f"{name}_orbits.csv")
    for k in range(len(o) // 2):
        ax.plot(o[f"x{k}"], o[f"y{k}"], color=TANK, lw=1)
    ax.set(title=lab, xlim=(-1, 1), ylim=(-1, 1), aspect="equal")
show(fig)
