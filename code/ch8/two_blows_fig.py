# Figure 8.5.2 -- the car x'' + 2x' + 5x from rest: one blow at t = 0, then a
# second blow of size e^{-pi/2} at t = pi/2 (Example 8.5.2); after it the car
# stands still.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
g = lambda u: 0.5 * np.exp(-u) * np.sin(2 * u) * (u >= 0)
t = np.linspace(0, 6, 1201)
A = np.exp(-np.pi / 2)
two = g(t) + A * g(t - np.pi / 2)
after = np.abs(two[t > np.pi / 2]).max()
print(f"second blow {A:.4f}; after it |x| <= {after:.1e}")
np.savetxt(DATA / "impulse_two.csv", np.c_[t, g(t), two], delimiter=",",
           header="t,g,two", comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b = figure("8.5.2", 1, 1, size=(5.5, 3.3))
b.plot(t, g(t), color=GRAY, ls="--", lw=0.9, label="one blow")
b.plot(t, two, color=CAR, lw=1.4, label="two blows")
b.set(xlabel="t", ylabel="x")
b.legend(fontsize=7)
left(b)
show(fig)
