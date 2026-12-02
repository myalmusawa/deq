# Figure 1.2.3 -- the relation x^2 - y^2 = 1 and the explicit solutions it contains.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

right = np.linspace(1, 3, 301)                 # branch x >= 1
left = -right[::-1]                            # branch x <= -1
x = np.r_[left, np.nan, right]                 # nan separates the two branches
upper = np.sqrt(x**2 - 1)                      # y = +sqrt(x^2 - 1)
lower = -upper                                 # y = -sqrt(x^2 - 1)

np.savetxt(DATA / "hyperbola.csv", np.c_[x, upper, lower], delimiter=",",
           header="x,upper,lower", comments="", fmt="%.5f")
print(len(x), "points")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["hyperbola.csv"])
