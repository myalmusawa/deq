# Figure 8.6.2 -- the quarter car with its wheel over the pothole of Example
# 8.5.3 at 60 km/h: body x1 and wheel x2 (Example 8.6.3).
import numpy as np
from pathlib import Path
from scipy import signal

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
m1, m2, k, c, kt = 300.0, 30.0, 20000.0, 1500.0, 160000.0
P1, P2, Q = [m1, c, k], [m2, c, k + kt], [c, k]
D = np.polysub(np.polymul(P1, P2), np.polymul(Q, Q))
tb = np.arange(0, 1.5, 0.0005)
y = np.where(tb < 0.5 / (60 / 3.6), -0.04, 0.0)
x1 = signal.lsim(signal.lti(np.polymul([kt], Q), D), y, tb)[1]
x2 = signal.lsim(signal.lti(np.polymul([kt], P1), D), y, tb)[1]
print(f"pothole: body down {-1000 * x1.min():.1f} mm, "
      f"wheel {-1000 * x2.min():.1f}")
np.savetxt(DATA / "two_mass.csv", np.c_[tb, 1000 * y, 1000 * x1, 1000 * x2],
           delimiter=",", header="t,y,x1,x2", comments="", fmt="%.4f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b = figure("8.6.2", 1, 1, size=(5.5, 3.3))
b.plot(tb, 1000 * y, color=GRAY, lw=0.9, label="road")
b.plot(tb, 1000 * x2, color=ORANGE, lw=1.2, label="wheel")
b.plot(tb, 1000 * x1, color=CAR, lw=1.4, label="body")
b.set(xlabel="t", ylabel="mm")
b.legend(fontsize=7)
left(b)
show(fig)
