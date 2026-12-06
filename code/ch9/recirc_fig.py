# Figure 9.1.3 -- the third of three tanks (1000 m^3 each, F = 5 m^3/min) after
# the intake jumps from 40 to 42, with R = 0, 1 and 5 m^3/min returned from
# tank 2 to 1 and from 3 to 2 (illustrative values), and one tank of 3000 m^3,
# the limit of a very large R. It prints when tank 3 reaches 41 and when it
# stays within 0.1 of 42.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
V, F, cin = 1000.0, 5.0, 42.0
t = np.arange(0, 2001, 2.0)
tf = np.arange(0, 2000.05, 0.1)               # a fine grid for the times


def tank3(R, tt):
    A = np.array([[-(F + R), R, 0], [F + R, -(F + 2 * R), R],
                  [0, F + R, -(F + R)]]) / V
    B = np.array([F * cin / V, 0, 0])
    s = solve_ivp(lambda s, X: A @ X + B, (0, tt[-1]), [40, 40, 40],
                  t_eval=tt, rtol=1e-10, atol=1e-12)
    return s.y[2]


cols = [t]
for R in (0.0, 1.0, 5.0):
    cols.append(tank3(R, t))
    c = tank3(R, tf)
    late = tf[np.nonzero(np.abs(c - cin) >= 0.1)[0][-1] + 1]
    print("R = %.0f: tank 3 reaches 41 at %.0f min, within 0.1 of 42 after"
          " %.0f min" % (R, tf[np.argmax(c >= 41)], late))
one = cin - 2 * np.exp(-F * t / (3 * V))
print(f"one tank of 3000 m^3: within 0.1 after {600 * np.log(20):.0f} min")
np.savetxt(DATA / "recirc.csv", np.c_[tuple(cols) + (one,)], delimiter=",",
           header="t,R0,R1,R5,one", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.1.3", 1, 1, size=(5.5, 3.4))
for c, n, col in zip(cols[1:], ("R = 0", "R = 1", "R = 5"), (TANK, ORANGE, TEAL)):
    a.plot(t, c, color=col, lw=1.2, label=n)
a.plot(t, one, color=GRAY, ls="--", lw=0.9, label="one tank of 3000 m^3")
a.set(xlabel="t (min)", ylabel="c3")
a.legend(fontsize=7)
show(fig)
