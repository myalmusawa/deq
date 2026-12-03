# Figure 8.2.2 -- the car x'' + 2x' + 5x = cos 3t from rest (Example 8.2.3):
# (a) the solution found by the transform and its steady state;
# (b) what is left, the transient e^{-t}(4 cos 2t - 7 sin 2t)/52.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
t = np.linspace(0, 8, 801)
xss = -np.cos(3 * t) / 13 + 3 * np.sin(3 * t) / 26
tr = np.exp(-t) * (4 * np.cos(2 * t) - 7 * np.sin(2 * t)) / 52
x = xss + tr
env = np.exp(-t) * np.sqrt(4**2 + 7**2) / 52
print(f"steady amplitude sqrt(13)/26 = {np.sqrt(13) / 26:.4f}; "
      f"x(0) = {x[0]:.1e}; transient below 1% of it after "
      f"t = {np.log(np.sqrt(65) / 52 / (0.01 * np.sqrt(13) / 26)):.2f}")
np.savetxt(DATA / "car_forced.csv", np.c_[t, x, xss, tr, env], delimiter=",",
           header="t,x,xss,tr,env", comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("8.2.2", 1, 2, size=(9, 3.2))
a.plot(t, xss, color=GRAY, ls="--", lw=0.9, label="steady state")
a.plot(t, x, color=CAR, lw=1.2, label="x(t)")
a.set(xlabel="t", ylabel="x", title="(a) solution and steady state")
a.legend(fontsize=7)
b.plot(t, tr, color=ORANGE, lw=1.2)
b.plot(t, env, color=GRAY, ls=":", lw=0.8)
b.plot(t, -env, color=GRAY, ls=":", lw=0.8)
b.set(xlabel="t", title="(b) transient x - x_ss")
left(a); left(b)
show(fig)
