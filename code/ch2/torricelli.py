# Figure 2.5.1 -- the leaking bucket h' = -sqrt(h) (illustrative units: cm and minutes).
# Buckets that emptied at t* = 2, 4, ..., 10 all pass through (11, 0) and stay empty.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
t = np.linspace(0, 12, 481)
cols = [t]
for ts in (2, 4, 6, 8, 10):
    cols.append(np.where(t < ts, (ts - t) ** 2 / 4, 0.0))   # h = (t* - t)^2 / 4, then 0
np.savetxt(DATA / "torricelli.csv", np.c_[tuple(cols)], delimiter=",",
           header="t,e2,e4,e6,e8,e10", comments="", fmt="%.5f")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["torricelli.csv"])
