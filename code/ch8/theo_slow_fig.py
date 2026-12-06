# Figure 8.7.2 -- theophylline every 8 hours when the half-life is 19 hours
# (acute pulmonary edema), 600 and 400 mg a day (step 5 of the case study;
# V = 0.45 L/kg x 70 kg and ka = 2 per hour as in Figure 8.7.1).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
V, ka = 0.45 * 70, 2.0

def level(D, T, thalf, t):                      # formula (8.7.3)
    k = np.log(2) / thalf
    n = np.floor(t / T) + 1
    th = t - (n - 1) * T
    S = lambda r: (np.exp(-r * th) * (1 - np.exp(-r * n * T))
                   / (1 - np.exp(-r * T)))
    return D * ka / (V * (ka - k)) * (S(k) - S(ka))

tb = np.linspace(0, 120, 4801)
c600, c400 = level(200, 8, 19, tb), level(400 / 3, 8, 19, tb)
print(f"600 mg/day peaks {c600.max():.1f}, 400 mg/day {c400.max():.1f}")
np.savetxt(DATA / "theo_b.csv", np.c_[tb, c600, c400], delimiter=",",
           header="t,c600,c400", comments="", fmt="%.4f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b = figure("8.7.2", 1, 1, size=(5.5, 3.4))
b.axhspan(10, 15, color=TEAL, alpha=0.12)
b.axhline(20, color=ORANGE, ls="--", lw=0.8)
b.plot(tb, c600, color=ORANGE, lw=1.2, label="600 mg/day")
b.plot(tb, c400, color=TEAL, lw=1.2, label="400 mg/day")
b.set(xlabel="t (h)", ylabel="C (mg/L)")
b.legend(fontsize=7)
left(b)
show(fig)
