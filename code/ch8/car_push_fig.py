# Figure 8.3.2 -- the car x'' + 2x' + 5x = 1 - U(t - 2) from rest, pushed for
# two seconds (Example 8.3.4): x = h(t) - h(t - 2) U(t - 2), with h the
# response to a push that never stops.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
U = lambda t: (t >= 0).astype(float)                  # the unit step U(t)
h = lambda u: 0.2 * (1 - np.exp(-u) * (np.cos(2 * u) + 0.5 * np.sin(2 * u)))
tc = np.linspace(0, 8, 801)
x = h(tc) - h(tc - 2) * U(tc - 2)
push = 1 - U(tc - 2)
print(f"car: x(2) = {h(2.0):.4f}, largest x = {x.max():.4f} "
      f"at t = {tc[x.argmax()]:.2f}")
np.savetxt(DATA / "car_push.csv", np.c_[tc, x, h(tc), push], delimiter=",",
           header="t,x,h,f", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b = figure("8.3.2", 1, 1, size=(5.5, 3.4))
b.plot(tc, h(tc), color=GRAY, ls=":", lw=0.8)          # if the push went on
b.plot(tc, x, color=CAR, lw=1.3)
b.step(tc, 0.1 * push, color=ORANGE, lw=0.8, where="post")
b.set(xlabel="t", ylabel="x")
left(b)
show(fig)
