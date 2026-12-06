# Figure 9.8.1 -- the coastal compartments of Section 9.8 (plant figures
# sourced, data/ch9/brine_sources.csv; geometry and the exchange speed
# ue = 0.02 m/s assumed): excess salinity in the three zones when the plant
# starts at t = 0 and stops at t = 4 days (step 5 of the case study).
import numpy as np
from pathlib import Path
from scipy.linalg import expm

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
rows = [l.strip().split(",") for l in open(DATA / "brine_sources.csv")
        if not l.startswith("#")][1:]
val = {name: float(x) for name, x, unit in rows}
Qp, Qin, Sa = val["product"] / 1e6, val["intake"] / 1e6, val["ambient"]
Qb, W = Qin - Qp, Qp * Sa
h, r = 10.0, np.array([500.0, 2000.0, 6000.0])
V = np.pi * np.diff(np.r_[0, r] ** 2) / 2 * h / 1e6
E12, E23, E3 = np.pi * r * h * 0.02 * 86400 / 1e6
A = np.array([[-(Qb + E12), E12, 0], [Qb + E12, -(Qb + E12 + E23), E23],
              [0, Qb + E23, -(Qb + E23 + E3)]]) / V[:, None]
us = np.linalg.solve(A, -np.array([W / V[0], 0, 0]))
t = np.arange(0, 8.0001, 0.02)
u = np.array([us - expm(A * s) @ us if s <= 4 else
              expm(A * (s - 4)) @ (us - expm(A * 4) @ us) for s in t])
np.savetxt(DATA / "brine_run.csv", np.c_[t, u], delimiter=",",
           header="t,u1,u2,u3", comments="", fmt="%.6f")
k = np.argmax(u[:, 0] >= 0.9 * us[0])
print(f"start: near zone reaches 90 % of {us[0]:.3f} after {24 * t[k]:.0f} h")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.8.1", 1, 1, size=(5.5, 3.4))
for j, (col, n) in enumerate(zip((TANK, TEAL, ORANGE), ("near", "middle", "far"))):
    a.plot(t, u[:, j], color=col, lw=1.2, label=n)
a.set(xlabel="t (days)", ylabel="excess g/L")
a.legend(fontsize=7)
show(fig)
