# Figure 1.3.3 -- direction field of T' = -k (T - Ta), the start (0, 88) and the tangent there.
# The solution curve is NOT drawn: the text reads only what the field itself guarantees.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

Ta, k, T0 = 24.0, 0.09, 88.0
f = lambda t, T: -k * (T - Ta)

# grid points and the slope f(t, T) at each of them
tt, TT = np.meshgrid(np.arange(1, 31, 2.5), np.arange(4, 100, 8))
slope = f(tt, TT)

# short segments of the same length on the page (axes: 31 min ~ 7.4 cm, 100 deg ~ 4.6 cm)
px, py, L = 7.4 / 31, 4.6 / 100, 0.32           # cm per unit, segment length in cm
n = np.hypot(px, py * slope)
du, dv = L * (px / n) / px, L * (py * slope / n) / py
np.savetxt(DATA / "coffee_field.csv",
           np.c_[(tt - du / 2).ravel(), (TT - dv / 2).ravel(), du.ravel(), dv.ravel()],
           delimiter=",", header="t,T,u,v", comments="", fmt="%.5f")

# the tangent line at the start: a lower bound because the solution is concave up
t = np.array([0.0, 10.0])
np.savetxt(DATA / "coffee_tangent.csv", np.c_[t, T0 + f(0, T0) * t],
           delimiter=",", header="t,T", comments="", fmt="%.4f")
# the exact solution, for Figure 1.3.4 only (Euler polygon against the true curve)
t = np.linspace(0, 30, 121)
np.savetxt(DATA / "coffee_ivp.csv", np.c_[t, Ta + (T0 - Ta) * np.exp(-k * t)],
           delimiter=",", header="t,T", comments="", fmt="%.4f")
print(slope.size, "segments")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.3.3", size=(6.4, 4))
field(ax, DATA / "coffee_field.csv", color="0.6")
ax.axhline(24, color=ORANGE, ls="--", lw=1.6, xmax=1)
tan = read(DATA / "coffee_tangent.csv")
ax.plot(tan["t"], tan["T"], color=COFFEE, ls="--", lw=1.6)
ax.plot([10], [30.4], "o", color=COFFEE, ms=4)
ax.text(10.6, 30.4, "$(10,\\ 30.4)$", color=COFFEE, va="center", bbox=dict(fc="white", ec="none", pad=1))
ax.plot([0], [88], "o", color=COFFEE)
ax.text(1.2, 93, "$(0,88)$", color=COFFEE, va="center", bbox=dict(fc="white", ec="none", pad=1))
ax.set(xlim=(0, 31), ylim=(0, 100), xticks=range(0, 31, 5), yticks=range(0, 101, 20),
       xlabel="time $t$ (min)", ylabel="temperature $T$")
left(ax)
show(fig)
