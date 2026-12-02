# Figure 3.1.1 -- the implicit solutions 3y - y^3 = x^3 + c of y' = x^2 / (1 - y^2).
# Each level curve is a graph over y: x = cbrt(3y - y^3 - c), so we sample y.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch3"
DATA.mkdir(parents=True, exist_ok=True)
ys = np.linspace(-2.4, 2.4, 961)
cols, names = [ys], ["y"]
for c in (-4, -2, 0, 2, 4):
    cols.append(np.cbrt(3 * ys - ys**3 - c))
    names.append(f"c{c + 4}")
np.savetxt(DATA / "implicit_curves.csv", np.c_[tuple(cols)], delimiter=",",
           header=",".join(names), comments="", fmt="%.5f")

# the solution through (0, 0) is the piece of c = 0 with |y| < 1
yy = np.linspace(-1, 1, 401)
np.savetxt(DATA / "implicit_solution.csv", np.c_[np.cbrt(3 * yy - yy**3), yy],
           delimiter=",", header="x,y", comments="", fmt="%.5f")
print("the solution through (0,0) lives on |x| <", round(2 ** (1 / 3), 4))

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["implicit_curves.csv", "implicit_solution.csv"])
