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

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["car_ivp.csv"])
