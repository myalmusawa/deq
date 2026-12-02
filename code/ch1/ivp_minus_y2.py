# Figure 1.3.1 -- three initial-value problems for y' = -y^2, each on its own interval.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

a = np.linspace(-0.78, 4, 300)       # y(0) = 1  ->  y = 1/(x+1)  on (-1, oo)
b = np.linspace(-4, 0.78, 300)       # y(0) = -1 ->  y = 1/(x-1)  on (-oo, 1)
np.savetxt(DATA / "ivp_plus.csv", np.c_[a, 1 / (a + 1)], delimiter=",",
           header="x,y", comments="", fmt="%.5f")
np.savetxt(DATA / "ivp_minus.csv", np.c_[b, 1 / (b - 1)], delimiter=",",
           header="x,y", comments="", fmt="%.5f")
print("ok")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["ivp_minus.csv", "ivp_plus.csv"])
