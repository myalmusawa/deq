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

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["pulse.csv", "step.csv"])
