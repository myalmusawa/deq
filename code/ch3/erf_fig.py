# Figure 3.2.2 -- solutions of y' - 2 x y = 1 from the formula y = e^(x^2) (y0 + (sqrt(pi)/2) erf(x)).
# The value y0 = -sqrt(pi)/2 separates two fates.
import numpy as np
from pathlib import Path
from scipy.special import erf, erfc

DATA = Path(__file__).resolve().parents[2] / "data" / "ch3"
DATA.mkdir(parents=True, exist_ok=True)
c = np.sqrt(np.pi) / 2
x = np.linspace(0, 3, 601)
cols, names = [x], ["x"]
for i, y0 in enumerate((-1.6, -1.2, -0.95, -0.82, -0.6, -0.2, 0.3)):
    cols.append(np.clip(np.exp(x**2) * (y0 + c * erf(x)), -9, 9))
    names.append(f"s{i}")
# the separating solution, written with erfc = 1 - erf to avoid cancellation
cols.append(-c * np.exp(x**2) * erfc(x))
names.append("sep")
np.savetxt(DATA / "erf_solutions.csv", np.c_[tuple(cols)], delimiter=",",
           header=",".join(names), comments="", fmt="%.5f")
print("separating solution at x = 3:", round(float(-c * np.exp(9) * erfc(3)), 5))

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["erf_solutions.csv"])
