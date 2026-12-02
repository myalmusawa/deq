# Figure 1.4.4 -- natural growth g(P) = r P (1 - P/K) of the fish stock against constant harvests h.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

r, K = 0.5, 1000.0                       # per year, tonnes (illustrative values)
P = np.linspace(0, K, 201)
np.savetxt(DATA / "logistic_rate.csv", np.c_[P, r * P * (1 - P / K)],
           delimiter=",", header="P,g", comments="", fmt="%.4f")

# equilibria where g(P) = h, i.e. P = K/2 +- sqrt(K^2/4 - h K / r)
rows = []
for h in (100.0, 125.0):
    d = np.sqrt(K**2 / 4 - h * K / r)
    rows += [(K / 2 - d, h), (K / 2 + d, h)]
np.savetxt(DATA / "harvest_points.csv", np.array(rows),
           delimiter=",", header="P,h", comments="", fmt="%.3f")
print("max growth", r * K / 4, "at P =", K / 2)
print("equilibria for h = 100:", [round(float(p), 1) for p, h in rows[:2]])

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["harvest_points.csv", "logistic_rate.csv"])
