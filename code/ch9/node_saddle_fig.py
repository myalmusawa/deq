# Figure 9.2.1 -- (a) a stable node: the two layers of the lake after a spill,
# c1 surface and c2 bottom (V = 19.4 million m^3 each, flood F = 1.33 and
# exchange q = 1 million m^3 a day; q is illustrative), clean water entering the
# bottom (Example 9.2.5). (b) a saddle: the pendulum near the top,
# phi'' = (g/l) phi with g/l = 9.81 (Example 9.2.4).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
V, F, q, w2 = 19.4, 1.33, 1.0, 9.81
lake = np.array([[-(F + q), F + q], [q, -(F + q)]]) / V
pend = np.array([[0, 1], [w2, 0]])
for name, A in (("lake", lake), ("pend", pend)):
    lam, P = np.linalg.eig(A)
    print(name, "eigenvalues", np.round(lam.real, 4), "slopes",
          np.round((P[1] / P[0]).real, 4))


def save(name, A, box, starts, T, arrow):
    (x0, x1), (y0, y1) = box
    X, Y = np.meshgrid(np.linspace(x0, x1, 11)[1:-1], np.linspace(y0, y1, 11)[1:-1])
    u, w = A[0, 0] * X + A[0, 1] * Y, A[1, 0] * X + A[1, 1] * Y
    n = np.hypot(u / (x1 - x0), w / (y1 - y0))
    n[n == 0] = 1
    du, dw = arrow * u / n, arrow * w / n
    np.savetxt(DATA / f"{name}_field.csv",
               np.c_[(X - du / 2).ravel(), (Y - dw / 2).ravel(), du.ravel(),
                     dw.ravel()], delimiter=",", header="x,y,u,v",
               comments="", fmt="%.6f")
    tt = np.linspace(0, T, 801)
    orb = []
    for s0 in starts:
        s = solve_ivp(lambda t, z: A @ z, (0, T), s0, t_eval=tt,
                      rtol=1e-10, atol=1e-12)
        inside = ((s.y[0] >= x0) & (s.y[0] <= x1) & (s.y[1] >= y0)
                  & (s.y[1] <= y1))
        orb += [np.where(inside, s.y[0], np.nan), np.where(inside, s.y[1], np.nan)]
    names = ",".join(f"x{k},y{k}" for k in range(len(starts)))
    np.savetxt(DATA / f"{name}_orbits.csv", np.column_stack(orb), delimiter=",",
               header=names, comments="", fmt="%.6f")


lake_starts = [(1, 0), (1, 0.3), (1, 0.7), (1, 1), (0.6, 1), (0.2, 1), (0, 1),
               (0.45, 1), (1, 0.15)]
save("lake", lake, ((0, 1), (0, 1)), lake_starts, 80, 0.07 * 1)
r = np.sqrt(w2)
pend_starts = [(0.25, -0.2), (0.25, -0.5), (0.25, -0.9), (-0.25, 0.2), (-0.25, 0.5),
               (-0.25, 0.9), (0.1, -0.9), (-0.1, 0.9), (0.25, -r * 0.25 * 1.02),
               (-0.25, r * 0.25 * 1.02), (0.25, -r * 0.25 * 0.98),
               (-0.25, r * 0.25 * 0.98)]
save("pend", pend, ((-0.25, 0.25), (-0.9, 0.9)), pend_starts, 3, 0.07)
print("to stop at the top from phi = 0.1: omega0 =", round(-r * 0.1, 3))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("9.2.1", 1, 2, size=(9, 4))
for ax, name, lab in ((a, "lake", "(a) lake layers: stable node"),
                      (b, "pend", "(b) pendulum at the top: saddle")):
    o = read(DATA / f"{name}_orbits.csv")
    for k in range(len(o) // 2):
        ax.plot(o[f"x{k}"], o[f"y{k}"], color=TANK, lw=1)
    ax.set_title(lab)
a.set(xlabel="c1 (surface)", ylabel="c2 (bottom)")
b.set(xlabel="phi", ylabel="omega")
show(fig)
