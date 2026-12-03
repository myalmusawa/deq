# Figure 8.3.1 -- inputs that switch, solved with the unit step:
# (a) the coffee, 88 degrees in a 24-degree room, carried to a 35-degree balcony
#     at t = 5 min (Example 8.3.2); (b) the car x'' + 2x' + 5x = 1 - U(t - 2)
#     from rest, pushed for two seconds (Example 8.3.4), x = h(t) - h(t-2) U(t-2).
import numpy as np
from pathlib import Path
from scipy.optimize import brentq

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
U = lambda t: (t >= 0).astype(float)                  # the unit step U(t)
k = 0.09
t = np.linspace(0, 40, 801)
room = 24 + 64 * np.exp(-k * t)
moved = room + 11 * (1 - np.exp(-k * (t - 5))) * U(t - 5)
Ta = 24 + 11 * U(t - 5)
T = lambda u: 24 + 64 * np.exp(-k * u) + 11 * (1 - np.exp(-k * (u - 5)))
print(f"coffee at t = 5: {24 + 64 * np.exp(-5 * k):.2f}; reaches 50 at "
      f"t = {brentq(lambda u: T(u) - 50, 5, 40):.2f} min on the balcony, "
      f"{np.log(64 / 26) / k:.2f} in the room")
np.savetxt(DATA / "coffee_move.csv", np.c_[t, room, moved, Ta], delimiter=",",
           header="t,room,moved,Ta", comments="", fmt="%.5f")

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
fig, (a, b) = figure("8.3.1", 1, 2, size=(9, 3.4))
a.plot(t, room, color=GRAY, ls="--", lw=0.9, label="stays in the room")
a.plot(t, moved, color=COFFEE, lw=1.3, label="balcony from t = 5")
a.step(t, Ta, color=GRAY, lw=0.7, where="post")
a.set(xlabel="t (min)", ylabel="T", title="(a) the coffee")
a.legend(fontsize=7)
b.plot(tc, h(tc), color=GRAY, ls=":", lw=0.8)          # if the push went on
b.plot(tc, x, color=CAR, lw=1.3)
b.step(tc, 0.1 * push, color=ORANGE, lw=0.8, where="post")
b.set(xlabel="t", ylabel="x", title="(b) the car pushed for 2 s")
left(a); left(b)
show(fig)
