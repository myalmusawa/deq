# Figure 9.6.2 -- the three tanks of Example 9.1.3 (R = 1) as a filter: the
# amplitude in each tank over the amplitude at the intake, against the period
# of the swing, from |(i w I - A)^{-1} f0| (Theorem 9.6.1).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
V, F, R = 1000.0, 5.0, 1.0
A = np.array([[-(F + R), R, 0], [F + R, -(F + 2 * R), R],
              [0, F + R, -(F + R)]]) / V
f0 = np.array([F * 0.5 / V, 0, 0])
P = np.geomspace(30, 4320, 200)               # periods in minutes
amp = np.array([abs(np.linalg.solve(2j * np.pi / p * np.eye(3) - A, f0)) / 0.5
                for p in P])
np.savetxt(DATA / "tide_ratio.csv", np.c_[P / 60, amp], delimiter=",",
           header="Ph,r1,r2,r3", comments="", fmt="%.6f")
for p in (12.42 * 60, 1440):
    r = abs(np.linalg.solve(2j * np.pi / p * np.eye(3) - A, f0)) / 0.5
    print(f"period {p / 60:.2f} h: ratios {np.round(r, 3)}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.6.2", 1, 1, size=(5.5, 3.4))
for j, col in zip(range(3), (TANK, TEAL, ORANGE)):
    a.semilogx(P / 60, amp[:, j], color=col, lw=1.2, label=f"tank {j + 1}")
a.axvline(12.42, color=GRAY, ls="--", lw=0.8)
a.set(xlabel="period (hours)", ylabel="ratio")
a.legend(fontsize=7)
show(fig)
