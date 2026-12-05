# Figure 9.1.2 -- three tanks of 1000 m^3 with F = 5 m^3/min and R m^3/min
# returned from tank 2 to 1 and from 3 to 2 (illustrative values, Example
# 9.1.3). The intake jumps from 40 to 42 at t = 0.
# (a) the three tanks with R = 1; (b) the third tank for R = 0, 1, 5, and one
#     tank of 3000 m^3 (the limit of a very large R).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
V, F, cin = 1000.0, 5.0, 42.0
t = np.arange(0, 2001, 2.0)


tf = np.arange(0, 2000.05, 0.1)   # a fine grid for the times in the text


def tanks(R, tt=t):
    A = np.array([[-(F + R), R, 0], [F + R, -(F + 2 * R), R],
                  [0, F + R, -(F + R)]]) / V
    B = np.array([F * cin / V, 0, 0])
    s = solve_ivp(lambda s, X: A @ X + B, (0, tt[-1]), [40, 40, 40],
                  t_eval=tt, rtol=1e-10, atol=1e-12)
    return s.y


def times(R):              # when tank 3 reaches 41, and stays within 0.1
    c = tanks(R, tf)[2]
    late = tf[np.nonzero(np.abs(c - cin) >= 0.1)[0][-1] + 1]
    return tf[np.argmax(c >= 41)], late


X1 = tanks(1.0)
one = cin - 2 * np.exp(-F * t / (3 * V))
cols, names = [t, *X1], ["t", "c1", "c2", "c3"]
for R in (0.0, 1.0, 5.0):
    if R != 1.0:
        cols.append(tanks(R)[2]); names.append(f"R{int(R)}")
    print("R = %.0f: tank 3 reaches 41 at %.0f min, within 0.1 of 42 "
          "after %.0f min" % (R, *times(R)))
print(f"one tank of 3000 m^3: within 0.1 after {600 * np.log(20):.0f} min")
cols.append(one); names.append("one")
np.savetxt(DATA / "three_tanks.csv", np.c_[tuple(cols)], delimiter=",",
           header=",".join(names), comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("9.1.2", 1, 2, size=(9, 3.3))
for c, n, col in zip(X1, ("tank 1", "tank 2", "tank 3"), (TANK, TEAL, ORANGE)):
    a.plot(t, c, color=col, lw=1.3, label=n)
a.set(xlabel="t (min)", ylabel="c", title="(a) R = 1")
a.legend(fontsize=7)
for c, n, col in zip((cols[4], X1[2], cols[5]), ("R = 0", "R = 1", "R = 5"),
                     (GRAY, ORANGE, TEAL)):
    b.plot(t, c, color=col, lw=1.2, label=n)
b.plot(t, one, color=GRAY, ls="--", lw=0.9, label="one tank 3000 m^3")
b.set(xlabel="t (min)", ylabel="c3", title="(b) third tank")
b.legend(fontsize=7)
show(fig)
