# Figure 4.1.5 -- the mixing tank of Section 1.4 (tau = 200 min, illustrative
# values) when the incoming water is 42 kg/m^3 for four hours only
# (0 < t < 240), then 40 again. Between jumps of the input the solution is
# c = u + (c_start - u) e^(-(t - t_start)/tau).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch4"
DATA.mkdir(parents=True, exist_ok=True)
tau = 200.0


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
fig, L = figure("4.1.5", 1, 1, size=(5.5, 3.8))
p = read(DATA / "pulse.csv")
L.plot([-100, 0, 0, 240, 240, 1200], [40, 40, 42, 42, 40, 40], color="0.55",
       ls="--", lw=1.4)
L.plot(np.r_[-100, p["t"]], np.r_[40, p["c"]], color=TANK, lw=2)
L.plot([240], [41.398], "o", color=TANK, ms=4)
L.text(255, 41.42, "$41.40$", color=TANK, va="bottom")
L.text(120, 42.02, "incoming water", color="0.4", fontsize=8, ha="center",
       va="bottom")
L.set(xlim=(-100, 1200), xticks=[0, 240, 600, 1200], ylim=(39.6, 42.5),
      yticks=[40, 41, 42], xlabel="$t$", ylabel="$c$")
left(L)
show(fig)
