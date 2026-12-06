# Figure 9.7.1 -- the first column of e^{At} for the three tanks of Example
# 9.1.3: a unit excess of salinity put into tank 1 at t = 0 spreads to tanks
# 2 and 3 (Example 9.7.2; the response to an impulse, Section 8.5).
import numpy as np
from pathlib import Path
from scipy.linalg import expm

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
A = np.array([[-6, 1, 0], [6, -7, 1], [0, 6, -6]]) / 1000
tp = np.arange(0, 1501, 5.0)
G = np.array([expm(s * A)[:, 0] for s in tp])
np.savetxt(DATA / "expm_pulse.csv", np.c_[tp, G], delimiter=",",
           header="t,g1,g2,g3", comments="", fmt="%.6f")
k = G[:, 2].argmax()
print("after 100 min:", np.round(expm(100 * A)[:, 0], 3))
print(f"tank 3 peaks at {G[k, 2]:.3f} when t = {tp[k]:.0f} min")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.7.1", 1, 1, size=(5.5, 3.4))
for j, col in zip(range(3), (TANK, TEAL, ORANGE)):
    a.plot(tp, G[:, j], color=col, lw=1.2, label=f"tank {j + 1}")
a.set(xlabel="t (min)")
a.legend(fontsize=7)
show(fig)
