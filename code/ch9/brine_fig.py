# Figure 9.8.1 -- the coastal compartments of Section 9.8 (geometry and
# exchange speed assumed; plant figures sourced, data/ch9/brine_sources.csv).
# (a) excess salinity in the three zones when the plant starts at t = 0 and
#     stops at t = 4 days (ue = 0.02 m/s);
# (b) the steady excess in the near zone against the exchange speed, for
#     Shuqaiq 3 alone and with Shuqaiq 4 at the same outfall, and the 10 %
#     coral limit.
import numpy as np
from pathlib import Path
from scipy.linalg import expm

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
rows = [l.strip().split(",") for l in open(DATA / "brine_sources.csv")
        if not l.startswith("#")][1:]
val = {name: float(x) for name, x, unit in rows}
Qp, Qin, Sa = val["product"] / 1e6, val["intake"] / 1e6, val["ambient"]
Qb = Qin - Qp
h, r = 10.0, np.array([500.0, 2000.0, 6000.0])
V = np.pi * np.diff(np.r_[0, r] ** 2) / 2 * h / 1e6


def model(ue, W, Qb=Qb):
    E12, E23, E3 = np.pi * r * h * ue * 86400 / 1e6
    M = np.array([[-(Qb + E12), E12, 0], [Qb + E12, -(Qb + E12 + E23), E23],
                  [0, Qb + E23, -(Qb + E23 + E3)]])
    return M / V[:, None], np.array([W / V[0], 0, 0])


A, f = model(0.02, Qp * Sa)
us = np.linalg.solve(A, -f)
t = np.arange(0, 8.0001, 0.02)
u = np.array([us - expm(A * s) @ us if s <= 4 else
              expm(A * (s - 4)) @ (us - expm(A * 4) @ us) for s in t])
np.savetxt(DATA / "brine_run.csv", np.c_[t, u], delimiter=",",
           header="t,u1,u2,u3", comments="", fmt="%.6f")
k = np.argmax(u[:, 0] >= 0.9 * us[0])
print(f"start: near zone reaches 90 % of {us[0]:.3f} after {24 * t[k]:.0f} h")
ue = np.geomspace(0.001, 0.1, 200)
Q4 = val["product4"] / 1e6
one = [np.linalg.solve(*model(e, Qp * Sa))[0] * -1 for e in ue]
two = [np.linalg.solve(*model(e, (Qp + Q4) * Sa, Qb + Q4 * Qb / Qp))[0] * -1
       for e in ue]
np.savetxt(DATA / "brine_ue.csv", np.c_[ue, one, two], delimiter=",",
           header="ue,one,two", comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("9.8.1", 1, 2, size=(9, 3.3))
for j, (col, n) in enumerate(zip((TANK, TEAL, ORANGE), ("near", "middle", "far"))):
    a.plot(t, u[:, j], color=col, lw=1.2, label=n)
a.set(xlabel="t (days)", ylabel="excess g/L", title="(a) start and stop")
a.legend(fontsize=7)
b.loglog(ue, one, color=TANK, lw=1.2, label="Shuqaiq 3")
b.loglog(ue, two, color=ORANGE, lw=1.2, label="Shuqaiq 3 and 4")
b.axhline(0.1 * Sa, color=GRAY, ls="--")
b.set(xlabel="exchange speed (m/s)", title="(b) near zone, steady")
b.legend(fontsize=7)
show(fig)
