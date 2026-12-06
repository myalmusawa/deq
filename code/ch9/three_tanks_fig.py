# Figure 9.1.2 -- three tanks of 1000 m^3 with F = 5 m^3/min and R = 1 m^3/min
# returned from tank 2 to 1 and from 3 to 2 (illustrative values, Example
# 9.1.3). The intake jumps from 40 to 42 at t = 0.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
V, F, R, cin = 1000.0, 5.0, 1.0, 42.0
A = np.array([[-(F + R), R, 0], [F + R, -(F + 2 * R), R],
              [0, F + R, -(F + R)]]) / V
B = np.array([F * cin / V, 0, 0])
t = np.arange(0, 2001, 2.0)
s = solve_ivp(lambda s, X: A @ X + B, (0, t[-1]), [40, 40, 40], t_eval=t,
              rtol=1e-10, atol=1e-12)
np.savetxt(DATA / "three_tanks.csv", np.c_[t, s.y.T], delimiter=",",
           header="t,c1,c2,c3", comments="", fmt="%.5f")
print("at t = 200:", np.round(s.y[:, 100], 2), " at t = 600:",
      np.round(s.y[:, 300], 2))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.1.2", 1, 1, size=(5.5, 3.4))
for c, n, col in zip(s.y, ("tank 1", "tank 2", "tank 3"), (TANK, TEAL, ORANGE)):
    a.plot(t, c, color=col, lw=1.3, label=n)
a.set(xlabel="t (min)", ylabel="c")
a.legend(fontsize=7)
show(fig)
