# Figure 9.7.1 -- the matrix exponential for the three tanks of Example 9.1.3.
# (a) tank 3 after the jump: exact, steps of e^{Ah} with h = 250 min (exact
#     at every step), and Euler's method with h = 150 and h = 250 min;
# (b) the first column of e^{At}: a unit excess of salt put into tank 1 at
#     t = 0 spreads to tanks 2 and 3 (the response to an impulse, 8.5).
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
    rows[:, 2] = np.clip(rows[:, 2], 38, 44)     # the book's frame is 39.6-42.6
    np.savetxt(DATA / f"expm_steps_{h}.csv", rows, delimiter=",",
               header="t,expm,euler", comments="", fmt="%.6f")
tp = np.arange(0, 1501, 5.0)
G = np.array([expm(s * A)[:, 0] for s in tp])
np.savetxt(DATA / "expm_pulse.csv", np.c_[tp, G], delimiter=",",
           header="t,g1,g2,g3", comments="", fmt="%.6f")
k = G[:, 2].argmax()
print(f"tank 3 peaks at {G[k, 2]:.3f} when t = {tp[k]:.0f} min")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("9.7.1", 1, 2, size=(9, 3.3))
a.plot(t, exact, color=GRAY, lw=1, label="exact")
for h, col in ((150, TEAL), (250, ORANGE)):
    d = read(DATA / f"expm_steps_{h}.csv")
    a.plot(d["t"], d["euler"], "o-", ms=3, color=col, lw=0.8,
           label=f"Euler h = {h}")
d = read(DATA / "expm_steps_250.csv")
a.plot(d["t"], d["expm"], "s", ms=4, color=TANK, label="expm h = 250")
a.set(ylim=(39.5, 42.5), xlabel="t (min)", ylabel="c3", title="(a) stepping")
a.legend(fontsize=7)
for j, col in zip(range(3), (TANK, TEAL, ORANGE)):
    b.plot(tp, G[:, j], color=col, lw=1.2, label=f"tank {j + 1}")
b.set(xlabel="t (min)", title="(b) first column of e^{At}")
b.legend(fontsize=7)
show(fig)
