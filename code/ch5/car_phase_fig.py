# Figure 5.3.2 -- the three cars of Figure 5.3.1 (x' = v, v' = -5x - c v with
# c = 0, 2, 6; illustrative values) in the phase plane (x, v): the field of
# directions and five orbits for each damper.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

k = 5.0                                   # k/m in 1/s^2
dampers = {"c0": 0.0, "c2": 2.0, "c6": 6.0}   # c/m in 1/s


def car(c):
    return lambda t, u: [u[1], -k * u[0] - c * u[1]]


# phase portraits in the window |x| <= 0.15, |v| <= 0.35
#    field arrows 0.22 cm long on panels 4.3 cm wide and 3.8 cm high
p = 4.3 / 0.3, 3.8 / 0.7                  # cm per metre, cm per (m/s)
xx, vv = np.meshgrid(np.linspace(-0.135, 0.135, 9), np.linspace(-0.315, 0.315, 9))
starts = [(0.1, 0.0), (-0.1, 0.0), (0.05, 0.0), (0.0, 0.3), (0.0, -0.3)]
for name, c in dampers.items():
    f, g = car(c)(0, [xx, vv])
    n = np.hypot(f * p[0], g * p[1])
    n[n == 0] = 1
    du, dv = 0.22 * f / n, 0.22 * g / n                # 0.22 cm on the page
    np.savetxt(DATA / f"car_field_{name}.csv",
               np.c_[(xx - du / 2).ravel(), (vv - dv / 2).ravel(), du.ravel(), dv.ravel()],
               delimiter=",", header="x,v,u,w", comments="", fmt="%.6f")
    tt = np.linspace(0, 12, 2401)
    orb = []
    for x0, v0 in starts:
        s = solve_ivp(car(c), (0, 12), [x0, v0], t_eval=tt, rtol=1e-10, atol=1e-12)
        orb += [s.y[0], s.y[1]]
    np.savetxt(DATA / f"car_orbits_{name}.csv", np.column_stack(orb), delimiter=",",
               header=",".join(f"x{j},v{j}" for j in range(len(starts))),
               comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.3.2", 1, 3, size=(10, 3.6))
for a, (name, c) in zip(ax, dampers.items()):
    field(a, DATA / f"car_field_{name}.csv", color=GRAY)
    o = read(DATA / f"car_orbits_{name}.csv")
    for j in range(len(starts)):
        a.plot(o[f"x{j}"], o[f"v{j}"], color=CAR, lw=1.3)
    a.set(xlim=(-0.15, 0.15), ylim=(-0.35, 0.35), title=f"$c={c:g}$", xlabel="$x$", ylabel="$v$")
    middle(a)
show(fig)
