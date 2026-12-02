# Figure 2.4.4 -- Euler iterates for x' = x(1 - x), x(0) = 0.1, with four step lengths,
# plotted against the time t = n h, together with the exact S-curve.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
for h in (0.5, 2.3, 2.5, 2.8):
    x, xs = 0.1, [0.1]
    for n in range(int(40 / h)):
        x = x + h * x * (1 - x)
        xs.append(x)
    t = h * np.arange(len(xs))
    np.savetxt(DATA / f"euler_logistic_{h}.csv", np.c_[t, xs], delimiter=",",
               header="t,x", comments="", fmt="%.5f")
t = np.linspace(0, 40, 400)
np.savetxt(DATA / "logistic_exact.csv", np.c_[t, 1 / (1 + 9 * np.exp(-t))], delimiter=",",
           header="t,x", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.4.4", 2, 2, size=(7, 5))
exact = read(DATA / "logistic_exact.csv")
for h, a in zip((0.5, 2.3, 2.5, 2.8), ax.flat):
    d = read(DATA / f"euler_logistic_{h}.csv")
    a.plot(exact["t"], exact["x"], color="0.6", ls="--", lw=1.6)
    a.plot(d["t"], d["x"], "-o", color=ORANGE, ms=2.5, lw=1.4)
    a.set(xlim=(0, 40), ylim=(0, 1.4), xticks=[0, 20, 40], yticks=[0, 1])
    a.set_title(f"$h={h}$", fontsize=10)
    left(a)
show(fig)
