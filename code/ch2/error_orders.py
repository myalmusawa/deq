# Figure 2.4.3 -- error at t = 7 of the three methods on the coffee problem, against the
# step h (log-log).  The slopes of the lines are the orders 1, 2 and 4.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
f = lambda t, T: -0.09 * (T - 24)
exact = 24 + 64 * np.exp(-0.63)

def step_euler(t, y, h): return y + h * f(t, y)
def step_heun(t, y, h):
    k1 = f(t, y); k2 = f(t + h, y + h * k1); return y + h * (k1 + k2) / 2
def step_rk4(t, y, h):
    k1 = f(t, y); k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2); k4 = f(t + h, y + h * k3)
    return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6

rows = []
for j in range(0, 9):
    h = 7 / 2**j
    errs = []
    for step in (step_euler, step_heun, step_rk4):
        t, y = 0.0, 88.0
        for _ in range(2**j):
            y, t = step(t, y, h), t + h
        errs.append(abs(exact - y))
    rows.append([h] + errs)
np.savetxt(DATA / "error_orders.csv", np.array(rows), delimiter=",",
           header="h,euler,heun,rk4", comments="", fmt="%.6e")
for r in rows:
    print(" ".join(f"{v:.3e}" for v in r))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.4.3", size=(6.4, 4.2))
e = read(DATA / "error_orders.csv")
for col, colour, marker, name, y in (("euler", COFFEE, "o", "Euler", 22), ("heun", TEAL, "s", "improved Euler", 1.2),
                                     ("rk4", ORANGE, "^", "Runge-Kutta", 0.045)):
    ax.loglog(e["h"], e[col], color=colour, marker=marker, ms=4, lw=2)
    ax.text(11, y, name, color=colour, va="center")
ax.axhline(0.5, color="0.55", ls=":", lw=1)
ax.text(0.021, 0.5, "$0.5$", fontsize=8, va="bottom")
ax.set(xlim=(0.02, 10), ylim=(1e-12, 50), yticks=[1e-12, 1e-9, 1e-6, 1e-3, 1], xlabel="$h$", ylabel="error")
left(ax)
show(fig)
