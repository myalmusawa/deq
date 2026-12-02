# Figure 1.3.2 -- the car after a bump: x'' + 2x' + 5x = 0, x(0) = 0.1, x'(0) = 0.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

t = np.linspace(0, 5, 401)
x = np.exp(-t) * (0.1 * np.cos(2 * t) + 0.05 * np.sin(2 * t))
np.savetxt(DATA / "car_ivp.csv", np.c_[t, x], delimiter=",",
           header="t,x", comments="", fmt="%.6f")
print("x(1) =", round(float(np.interp(1, t, x)), 4))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.3.2", size=(6.4, 4))
ax.plot(t, x, color=CAR, lw=1.6)
ax.plot([-0.05, 0.75], [0.1, 0.1], color=ORANGE, lw=2)
ax.plot([0], [0.1], "o", color=ORANGE)
ax.text(0.2, 0.102, "$x(0)=0.1,\\quad x'(0)=0$", color=ORANGE, va="bottom")
ax.set(xlim=(-0.1, 5.3), ylim=(-0.035, 0.125), xticks=[1, 2, 3, 4, 5], yticks=[-0.02, 0.05, 0.1],
       xlabel="$t$", ylabel="$x$")
middle(ax)
show(fig)
