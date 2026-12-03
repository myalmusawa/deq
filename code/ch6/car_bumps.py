# Figure 6.3.1 -- the car on evenly spaced bumps (Example 6.3.2), illustrative values:
# x'' + 2x' + 5x = cos 3t from rest, x = transient + steady state, checked with solve_ivp.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch6"
DATA.mkdir(parents=True, exist_ok=True)

t = np.linspace(0, 12, 1201)
steady = -np.cos(3 * t) / 13 + 3 * np.sin(3 * t) / 26
transient = np.exp(-t) * (np.cos(2 * t) / 13 - 7 * np.sin(2 * t) / 52)
x = steady + transient
s = solve_ivp(lambda t, u: [u[1], np.cos(3 * t) - 2 * u[1] - 5 * u[0]], (0, 12), [0, 0],
              t_eval=t, rtol=1e-10, atol=1e-12)
print(f"largest difference formula - solve_ivp: {abs(s.y[0] - x).max():.1e} m")
print(f"steady amplitude {np.sqrt(13) / 26:.4f} m")
for T in (2, 4, 6):
    print(f"t = {T} s: |transient| <= {np.exp(-T) * np.hypot(1 / 13, 7 / 52):.4f} m")
np.savetxt(DATA / "car_bumps.csv", np.c_[t, x, steady, transient], delimiter=",",
           header="t,x,steady,transient", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("6.3.1", 1, 1, size=(7, 3.4))
ax.plot(t, x, color=CAR, lw=1.8, label="solution x")
ax.plot(t, steady, color=ORANGE, lw=1.3, ls="--", label="steady state")
ax.plot(t, transient, color=GRAY, lw=1.0, label="transient")
ax.axhline(0, color=GRAY, lw=0.5)
ax.set(xlim=(0, 12), ylim=(-0.2, 0.2), xlabel="$t$ (s)", ylabel="$x$ (m)")
ax.legend(fontsize=8, frameon=False, ncol=3)
left(ax)
show(fig)
