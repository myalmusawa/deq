# Figure 9.6.1 -- the tide at the intake (period 12.42 h, illustrative
# amplitude 0.5) and the three tanks of Example 9.1.3 (R = 1).
# (a) the intake, tank 1 and tank 3 over two days, long after the start;
# (b) the amplitude ratio in each tank against the period of the forcing.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
V, F, R = 1000.0, 5.0, 1.0
A = np.array([[-(F + R), R, 0], [F + R, -(F + 2 * R), R],
              [0, F + R, -(F + R)]]) / V
w = 2 * np.pi / (12.42 * 60)
f0 = np.array([F * 0.5 / V, 0, 0])
s = solve_ivp(lambda t, u: A @ u + f0 * np.sin(w * t), (0, 7000), [0, 0, 0],
              max_step=5, dense_output=True)
t = np.arange(4000, 6881, 5.0)
u = s.sol(t)
np.savetxt(DATA / "tide_tanks.csv",
           np.c_[(t - 4000) / 60, 40 + 0.5 * np.sin(w * t), 40 + u[0], 40 + u[2]],
           delimiter=",", header="h,cin,c1,c3", comments="", fmt="%.5f")
P = np.geomspace(30, 4320, 200)                # periods in minutes
amp = np.array([abs(np.linalg.solve(2j * np.pi / p * np.eye(3) - A, f0)) / 0.5
                for p in P])
np.savetxt(DATA / "tide_ratio.csv", np.c_[P / 60, amp], delimiter=",",
           header="Ph,r1,r2,r3", comments="", fmt="%.6f")
print("ratios at 12.42 h:",
      np.round(abs(np.linalg.solve(1j * w * np.eye(3) - A, f0)) / 0.5, 3))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("9.6.1", 1, 2, size=(9, 3.3))
d = read(DATA / "tide_tanks.csv")
a.plot(d["h"], d["cin"], color=GRAY, lw=0.9, label="intake")
a.plot(d["h"], d["c1"], color=TANK, lw=1.2, label="tank 1")
a.plot(d["h"], d["c3"], color=ORANGE, lw=1.2, label="tank 3")
a.set(xlabel="hours", ylabel="c", title="(a) two days of tide")
a.legend(fontsize=7)
for j, col in zip(range(3), (TANK, TEAL, ORANGE)):
    b.semilogx(P / 60, amp[:, j], color=col, lw=1.2, label=f"tank {j + 1}")
b.axvline(12.42, color=GRAY, ls="--", lw=0.8)
b.set(xlabel="period (hours)", ylabel="ratio", title="(b) what passes")
b.legend(fontsize=7)
show(fig)
