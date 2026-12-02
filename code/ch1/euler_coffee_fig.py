# Figure 1.3.4 -- the Euler polygon for h = 2 (data only; the method itself is in euler_coffee.py).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
k = 0.09
ts = np.arange(0, 12, 2.0)
Ts = 24 + 64 * (1 - 2 * k) ** np.arange(len(ts))
np.savetxt(DATA / "euler_h2.csv", np.c_[ts, Ts], delimiter=",", header="t,T", comments="", fmt="%.4f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.3.4", size=(6.4, 4))
exact = read(DATA / "coffee_ivp.csv")
keep = exact["t"] <= 10.6
ax.plot(exact["t"][keep], exact["T"][keep], color=COFFEE, lw=2)
ax.plot(ts, Ts, "-o", color=ORANGE, lw=1.6, ms=4)
ax.text(5.6, 62, "exact solution", color=COFFEE, va="bottom")
ax.text(5.4, 57, "Euler, $h=2$", color=ORANGE, ha="right", va="top")
ax.annotate("", xy=(10.25, 47.73), xytext=(10.25, 50.02), arrowprops=dict(arrowstyle="<->", color="0.4"))
ax.text(10.3, 48.9, "error", fontsize=8, va="center")
ax.set(xlim=(0, 10.6), ylim=(40, 92), xticks=range(0, 11, 2), yticks=range(40, 91, 10),
       xlabel="time $t$ (min)", ylabel="temperature $T$")
left(ax, grid=True)
show(fig)
