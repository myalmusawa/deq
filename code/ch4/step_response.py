# Figure 4.1.2 -- the mixing tank of Section 1.4 (V = 1000 m^3, F = 5 m^3/min, tau = V/F = 200 min,
# illustrative values) when the salinity of the incoming water changes.
#   left:  a step from 40 to 42 kg/m^3 at t = 0, with tangents at t = 0 and t = tau;
#   right: a 4-hour pulse (42 for 0 < t < 240, then 40 again).
# Between jumps of the input the solution is c = u + (c_start - u) e^(-(t - t_start)/tau).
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


def pulse(t, d=240.0, lo=40.0, hi=42.0):
    top = hi + (lo - hi) * np.exp(-np.minimum(t, d) / tau)       # value while the pulse lasts
    end = hi + (lo - hi) * np.exp(-d / tau)                        # value when it ends
    return np.where(t <= d, top, lo + (end - lo) * np.exp(-(t - d) / tau))


tp = np.linspace(0, 1200, 601)
np.savetxt(DATA / "pulse.csv", np.c_[tp, pulse(tp)], delimiter=",", header="t,c", comments="",
           fmt="%.5f")
peak = pulse(np.array([240.0]))[0]
print(f"4-hour pulse: peak {peak:.3f}; back within 0.1 of 40 at t = {240 + tau * np.log((peak - 40) / 0.1):.1f}")
for d in (30, 60, 240):
    print(f"pulse of {d:3d} min raises the tank by {2 * (1 - np.exp(-d / tau)):.3f} (2 d/tau = {2 * d / tau:.2f})")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("4.1.2", 1, 2, size=(9.4, 3.8))
p, s = read(DATA / "pulse.csv"), read(DATA / "step.csv")
L, R = ax
L.plot([-100, 0, 0, 240, 240, 1200], [40, 40, 42, 42, 40, 40], color="0.55", ls="--", lw=1.4)
L.plot(np.r_[-100, p["t"]], np.r_[40, p["c"]], color=TANK, lw=2)
L.plot([240], [41.398], "o", color=TANK, ms=4)
L.text(255, 41.42, "$41.40$", color=TANK, va="bottom")
L.text(120, 42.02, "incoming water", color="0.4", fontsize=8, ha="center", va="bottom")
L.set(xlim=(-100, 1200), xticks=[0, 240, 600, 1200])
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
    R.annotate("", xy=(x0 + 200, 42.25), xytext=(x0, 42.25), arrowprops=dict(arrowstyle="<->", color=ORANGE))
    R.text(x0 + 100, 42.28, "$\\tau$", fontsize=8, ha="center", va="bottom")
R.set(xlim=(0, 1000), xticks=[0, 200, 400, 600, 1000])
for a in ax:
    a.set(ylim=(39.6, 42.5), yticks=[40, 41, 42], xlabel="$t$", ylabel="$c$")
    left(a)
show(fig)
