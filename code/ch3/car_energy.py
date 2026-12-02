# Figure 3.3.1 -- the car after the bump in the (x, v) plane (illustrative values of Example 1.3.3).
# Without a damper, x'' + 5x = 0, the energy 5x^2/2 + v^2/2 is constant: ellipses.
# With the damper, x'' + 2x' + 5x = 0, the solution x = e^(-t) (0.1 cos 2t + 0.05 sin 2t)
# spirals in, and the energy falls at the rate 2 v^2.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch3"
DATA.mkdir(parents=True, exist_ok=True)
th = np.linspace(0, 2 * np.pi, 361)
cols, names = [], []
for E in (0.005, 0.0125, 0.025, 0.04):            # energy per unit mass, in J/kg
    cols += [np.sqrt(2 * E / 5) * np.cos(th), np.sqrt(2 * E) * np.sin(th)]
    names += [f"x{E}", f"v{E}"]
np.savetxt(DATA / "car_ellipses.csv", np.c_[tuple(cols)], delimiter=",",
           header=",".join(names), comments="", fmt="%.6f")

t = np.linspace(0, 6, 1201)
x = np.exp(-t) * (0.1 * np.cos(2 * t) + 0.05 * np.sin(2 * t))
v = np.exp(-t) * (-0.25 * np.sin(2 * t))           # x' simplifies to this
np.savetxt(DATA / "car_spiral.csv", np.c_[x, v], delimiter=",", header="x,v",
           comments="", fmt="%.6f")
E = 2.5 * x**2 + 0.5 * v**2
print("undamped: largest speed", round(np.sqrt(0.05), 4), "m/s at x = 0")
print("damped: energy at t = 0, 1, 2:", [round(float(E[i]), 5) for i in (0, 200, 400)])

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["car_ellipses.csv", "car_spiral.csv"])
