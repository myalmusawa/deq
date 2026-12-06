# Figure 8.3.1 -- the coffee, 88 degrees in a 24-degree room, carried to a
# 35-degree balcony at t = 5 min (Example 8.3.2): T solved with the unit step.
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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("8.3.1", 1, 1, size=(5.5, 3.4))
a.plot(t, room, color=GRAY, ls="--", lw=0.9, label="stays in the room")
a.plot(t, moved, color=COFFEE, lw=1.3, label="balcony from t = 5")
a.step(t, Ta, color=GRAY, lw=0.7, where="post")
a.set(xlabel="t (min)", ylabel="T")
a.legend(fontsize=7)
left(a)
show(fig)
