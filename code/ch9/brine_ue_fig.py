# Figure 9.8.2 -- the steady excess salinity in the near zone of Section 9.8
# against the exchange speed ue (assumed), for Shuqaiq 3 alone and with
# Shuqaiq 4 at the same outfall (sourced capacities, the same recovery), and
# the 10 % coral limit (step 6 of the case study).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
rows = [l.strip().split(",") for l in open(DATA / "brine_sources.csv")
        if not l.startswith("#")][1:]
val = {name: float(x) for name, x, unit in rows}
Qp, Qin, Sa = val["product"] / 1e6, val["intake"] / 1e6, val["ambient"]
Q4, Qb = val["product4"] / 1e6, Qin - Qp
h, r = 10.0, np.array([500.0, 2000.0, 6000.0])


def near(ue, W, Qb):                  # u1 from the formulas of Theorem 9.8.1
    E12, E23, E3 = np.pi * np.outer(r, ue) * h * 86400 / 1e6
    u3 = W / (Qb + E3)
    u2 = (W + E23 * u3) / (Qb + E23)
    return (W + E12 * u2) / (Qb + E12)


ue = np.geomspace(0.001, 0.1, 200)
one = near(ue, Qp * Sa, Qb)
two = near(ue, (Qp + Q4) * Sa, Qb * (Qp + Q4) / Qp)
np.savetxt(DATA / "brine_ue.csv", np.c_[ue, one, two], delimiter=",",
           header="ue,one,two", comments="", fmt="%.6f")
limit = val["threshold"] * Sa
for name, u in (("Shuqaiq 3", one), ("with Shuqaiq 4", two)):
    print(f"{name}: the near zone passes {limit} g/L below ue = "
          f"{ue[np.argmax(u < limit)]:.4f} m/s")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.8.2", 1, 1, size=(5.5, 3.4))
a.loglog(ue, one, color=TANK, lw=1.2, label="Shuqaiq 3")
a.loglog(ue, two, color=ORANGE, lw=1.2, label="Shuqaiq 3 and 4")
a.axhline(limit, color=GRAY, ls="--")
a.set(xlabel="exchange speed (m/s)", ylabel="excess g/L")
a.legend(fontsize=7)
show(fig)
