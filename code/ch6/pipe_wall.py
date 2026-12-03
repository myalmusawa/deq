# Figure 6.5.1 -- steady temperature across a pipe wall (6.5.4), from T1 = 30 on the
# inside to T2 = 45 on the outside (illustrative values), against the relative
# position (r - r1)/(r2 - r1), for a thin wall (r2/r1 = 1.15) and a thick one (4).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch6"
DATA.mkdir(parents=True, exist_ok=True)

T1, T2 = 30.0, 45.0
s = np.linspace(0, 1, 201)                       # relative position in the wall
cols = [s]
for ratio in (1.15, 4.0):
    r = 1 + (ratio - 1) * s                      # r / r1
    T = T1 + (T2 - T1) * np.log(r) / np.log(ratio)
    cols.append(T)
    gap = (T - (T1 + (T2 - T1) * s)).max()
    print(f"r2/r1 = {ratio}: mid-wall {T[100]:.2f}, largest gap above the line "
          f"{gap:.2f} degrees")
k, l = 0.4, 1.0                                  # Example 6.5.5
Q = 2 * np.pi * k * l * (T1 - T2) / np.log(1.15)
print(f"Example 6.5.5: Q = {Q:.0f} W per metre "
      f"(plane-wall formula: {k * 2 * np.pi * 0.2 * (T1 - T2) / 0.03:.0f} W)")
np.savetxt(DATA / "pipe_wall.csv", np.c_[cols].T, delimiter=",",
           header="s,thin,thick", comments="", fmt="%.4f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("6.5.1", 1, 1, size=(6, 3.6))
ax.plot(s, cols[1], color=TANK, lw=1.8, label="thin wall, r2/r1 = 1.15")
ax.plot(s, cols[2], color=ORANGE, lw=1.8, label="thick wall, r2/r1 = 4")
ax.plot([0, 1], [T1, T2], color=GRAY, lw=1, ls=":", label="straight line")
ax.set(xlim=(0, 1), ylim=(29, 46), xlabel="(r - r1)/(r2 - r1)", ylabel="T (deg C)")
ax.legend(fontsize=8, frameon=False)
left(ax)
show(fig)
