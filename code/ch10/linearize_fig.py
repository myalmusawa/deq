# Figure 10.1.2 -- near the coexistence point the linearized system
# u' = J u follows the predator-prey model with a limited prey closely;
# far from it, it does not (it even takes the prey below zero).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch10"
DATA.mkdir(parents=True, exist_ok=True)
a, b, c, d, K = 1, 0.002, 0.5, 0.0005, 3000
xs, ys = c / d, a / b * (1 - c / (d * K))
J = np.array([[-a * xs / K, -b * xs], [d * ys, 0.0]])
f = lambda t, z: [a * z[0] * (1 - z[0] / K) - b * z[0] * z[1],
                  -c * z[1] + d * z[0] * z[1]]
tt = np.linspace(0, 40, 2001)
cols, names = [], []
for k, z0 in enumerate(((1200, ys), (1000, 900))):
    s = solve_ivp(f, (0, 40), z0, t_eval=tt, rtol=1e-10, atol=1e-10)
    l = solve_ivp(lambda t, u: J @ u, (0, 40), (z0[0] - xs, z0[1] - ys),
                  t_eval=tt, rtol=1e-10, atol=1e-10)
    cols += [s.y[0], s.y[1], xs + l.y[0], ys + l.y[1]]
    names += [f"x{k}", f"y{k}", f"lx{k}", f"ly{k}"]
    print(f"start ({z0[0]}, {z0[1]:.1f}): least prey, model {s.y[0].min():.1f},"
          f" linear {xs + l.y[0].min():.1f}")
np.savetxt(DATA / "lin_compare.csv", np.column_stack(cols), delimiter=",",
           header=",".join(names), comments="", fmt="%.3f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("10.1.2", 1, 1, size=(5.6, 4))
o = read(DATA / "lin_compare.csv")
for k in range(2):
    ax.plot(o[f"x{k}"], o[f"y{k}"], color=FISH, lw=1.2)
    ax.plot(o[f"lx{k}"], o[f"ly{k}"], color=ORANGE, lw=1, ls="--")
ax.axvline(0, color=GRAY, lw=0.6)
ax.plot([xs], [ys], "o", color=INK)
ax.set(xlabel="prey x", ylabel="predator y")
show(fig)
