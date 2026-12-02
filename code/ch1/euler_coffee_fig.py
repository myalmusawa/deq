# Figure 1.3.4 -- the Euler polygon for h = 2 (data only; the method itself is in euler_coffee.py).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
k = 0.09
ts = np.arange(0, 12, 2.0)
Ts = 24 + 64 * (1 - 2 * k) ** np.arange(len(ts))
np.savetxt(DATA / "euler_h2.csv", np.c_[ts, Ts], delimiter=",", header="t,T", comments="", fmt="%.4f")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["euler_h2.csv"])
