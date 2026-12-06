# Figure 9.7.2 -- tank 3 of Example 9.1.3 after the jump: the exact solution,
# steps of e^{Ah} with h = 250 min (exact at every step), and Euler's method
# with h = 150 and h = 250 min. Euler values outside 38-44 are cut to that
# range in the file, so that they leave the book's frame (39.6-42.6).
import numpy as np
from pathlib import Path
from scipy.linalg import expm

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
A = np.array([[-6, 1, 0], [6, -7, 1], [0, 6, -6]]) / 1000
u0 = np.array([-2.0, -2.0, -2.0])
t = np.arange(0, 3001, 10.0)
exact = np.array([42 + (expm(s * A) @ u0)[2] for s in t])
np.savetxt(DATA / "expm_exact.csv", np.c_[t, exact], delimiter=",",
           header="t,c3", comments="", fmt="%.6f")
for h in (150, 250):
    E, u, v, rows = expm(h * A), u0.copy(), u0.copy(), [(0, 40, 40)]
    for k in range(1, 3000 // h + 1):
        u, v = E @ u, v + h * (A @ v)
        rows.append((k * h, 42 + u[2], 42 + v[2]))
    rows = np.array(rows)
    print(f"h = {h}: Euler at the last step {rows[-1, 2]:.2f}")
    rows[:, 2] = np.clip(rows[:, 2], 38, 44)
    np.savetxt(DATA / f"expm_steps_{h}.csv", rows, delimiter=",",
               header="t,expm,euler", comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.7.2", 1, 1, size=(5.5, 3.4))
a.plot(t, exact, color=GRAY, lw=1, label="exact")
for h, col in ((150, TEAL), (250, ORANGE)):
    d = read(DATA / f"expm_steps_{h}.csv")
    a.plot(d["t"], d["euler"], "o-", ms=3, color=col, lw=0.8,
           label=f"Euler h = {h}")
d = read(DATA / "expm_steps_250.csv")
a.plot(d["t"], d["expm"], "s", ms=4, color=TANK, label="expm h = 250")
a.set(ylim=(39.5, 42.5), xlabel="t (min)", ylabel="c3")
a.legend(fontsize=7)
show(fig)
