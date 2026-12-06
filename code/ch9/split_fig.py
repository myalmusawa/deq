# Figure 9.4.2 -- the eigenvalues of the three tanks (per 1000 min) as the
# recirculation R grows from 0: the eigenvalue -5, three times repeated at
# R = 0, splits at once, like the square root of R.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)


def M(R, F=5.0):                       # 1000 A for the three tanks
    return np.array([[-(F + R), R, 0], [F + R, -(F + 2 * R), R],
                     [0, F + R, -(F + R)]])


R = np.r_[0, np.geomspace(1e-6, 2, 400)]
mu = np.array([np.sort(np.linalg.eigvals(M(r)).real) for r in R])
np.savetxt(DATA / "split.csv", np.c_[R, mu], delimiter=",",
           header="R,m1,m2,m3", comments="", fmt="%.6f")
print("R = 1:", np.round(np.sort(np.linalg.eigvals(M(1.0)).real), 4),
      " R = 2:", np.round(mu[-1], 3))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.4.2", 1, 1, size=(5.5, 3.4))
for j in range(3):
    a.plot(R, mu[:, j], color=TEAL, lw=1.3)
a.set(xlabel="R", ylabel="1000 lambda")
show(fig)
