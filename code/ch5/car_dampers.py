# Figures 5.3.1 and 5.3.2 -- the car after the bump, x'' + c x' + 5x = 0 with
# x(0) = 0.1 m, v(0) = 0 (illustrative values of Example 1.3.3), as the system
# x' = v, v' = -5x - c v, for three dampers: none (c = 0), worn (c = 2) and
# strong (c = 6). Time curves, and phase portraits with field and orbits.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

k = 5.0                                   # k/m in 1/s^2
dampers = {"c0": 0.0, "c2": 2.0, "c6": 6.0}   # c/m in 1/s


def car(c):
    return lambda t, u: [u[1], -k * u[0] - c * u[1]]


# 1) x(t) from the bump, for 8 seconds
t = np.linspace(0, 8, 801)
cols = [t]
for name, c in dampers.items():
    s = solve_ivp(car(c), (0, 8), [0.1, 0.0], t_eval=t, rtol=1e-10, atol=1e-12)
    x, v = s.y
    cols += [x, v]
    up = np.where(np.diff(np.sign(x)) != 0)[0]        # sign changes of x
    late = np.where(abs(x) > 0.005)[0]
    settle = (f"after t = {t[late[-1] + 1]:.2f} s" if late[-1] + 1 < len(t)
              else "never in 8 s")
    print(f"c = {c:g}: x changes sign {len(up)} times in 8 s; |x| < 5 mm for good {settle}")
np.savetxt(DATA / "car_dampers_t.csv", np.column_stack(cols), delimiter=",",
           header="t,x0,v0,x2,v2,x6,v6", comments="", fmt="%.6f")
print(f"without damper the period is 2 pi / sqrt(5) = {2 * np.pi / np.sqrt(k):.3f} s")
print(f"with c = 2 the zeros of x come every pi/2 = {np.pi / 2:.3f} s")

# 2) phase portraits in the window |x| <= 0.15, |v| <= 0.35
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

# The figures as the book draws them, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.3.1", size=(6.6, 3.8))
ax.axhline(0, color=GRAY, lw=0.8)
for j, (name, colour, label) in enumerate([("0", CAR, "no damper, c = 0"),
                                           ("2", ORANGE, "worn, c = 2"),
                                           ("6", TEAL, "strong, c = 6")]):
    ax.plot(t, cols[1 + 2 * j], color=colour, lw=1.8, label=label)
ax.legend(fontsize=8, frameon=False)
ax.set(xlim=(0, 8), ylim=(-0.11, 0.11), xlabel="$t$ (s)", ylabel="$x$ (m)")
left(ax)
show(fig)

fig, ax = figure("5.3.2", 1, 3, size=(10, 3.6))
for a, (name, c) in zip(ax, dampers.items()):
    field(a, DATA / f"car_field_{name}.csv", color=GRAY)
    o = read(DATA / f"car_orbits_{name}.csv")
    for j in range(len(starts)):
        a.plot(o[f"x{j}"], o[f"v{j}"], color=CAR, lw=1.3)
    a.set(xlim=(-0.15, 0.15), ylim=(-0.35, 0.35), title=f"$c={c:g}$", xlabel="$x$", ylabel="$v$")
    middle(a)
show(fig)
