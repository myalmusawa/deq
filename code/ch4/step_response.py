# Figure 4.1.2 -- the mixing tank of Section 1.4 (V = 1000 m^3, F = 5 m^3/min,
# tau = V/F = 200 min, illustrative values) after a step in the salinity of the
# incoming water from 40 to 42 kg/m^3 at t = 0, with tangents at t = 0 and
# t = tau: c = 42 - 2 e^(-t/tau).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch4"
DATA.mkdir(parents=True, exist_ok=True)
tau = 200.0

print("fraction p of the gap closed after t_p = tau ln(1/(1 - p)):")
for p in (0.5, 1 - np.exp(-1), 0.9, 0.95, 0.975, 0.99):
    print(f"  p = {100 * p:5.1f}%   t_p / tau = {np.log(1 / (1 - p)):.3f}   t_p = {tau * np.log(1 / (1 - p)):6.1f} min")
for jump in (2, 4):                  # absolute tolerance 0.1 kg/m^3
    print(f"step of {jump}: within 0.1 after {tau * np.log(jump / 0.1):.1f} min")

t = np.linspace(0, 1000, 501)
step = 42 - 2 * np.exp(-t / tau)
np.savetxt(DATA / "step.csv", np.c_[t, step], delimiter=",", header="t,c", comments="", fmt="%.5f")
print(f"c(tau) = {42 - 2 * np.exp(-1):.3f},  c(3 tau) = {42 - 2 * np.exp(-3):.3f}")


# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, R = figure("4.1.2", 1, 1, size=(5.5, 3.8))
s = read(DATA / "step.csv")
R.axhline(42, color="0.7", ls="--", lw=1)
R.plot(s["t"], s["c"], color=TANK, lw=2)
R.plot([0, 200], [40, 42], color=ORANGE, lw=1.4)
R.plot([200, 400], [41.2642, 42], color=ORANGE, lw=1.4)
R.plot([200, 400], [42, 42], "o", color=ORANGE, ms=3)
R.plot([200, 600], [41.2642, 41.9004], "o", color=TANK, ms=4)
for x0, y0 in ((200, 41.2642), (600, 41.9004)):
    R.plot([x0, x0], [39.6, y0], color="0.6", ls=":", lw=1)
R.text(205, 41.24, "$41.26$", color=TANK, va="top")
R.text(605, 41.86, "$41.90$", color=TANK, va="top")
for x0 in (0, 200):
    R.annotate("", xy=(x0 + 200, 42.25), xytext=(x0, 42.25),
               arrowprops=dict(arrowstyle="<->", color=ORANGE))
    R.text(x0 + 100, 42.28, "$\\tau$", fontsize=8, ha="center", va="bottom")
R.set(xlim=(0, 1000), xticks=[0, 200, 400, 600, 1000], ylim=(39.6, 42.5),
      yticks=[40, 41, 42], xlabel="$t$", ylabel="$c$")
left(R)
show(fig)
