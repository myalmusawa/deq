# Figure 8.7.1 -- theophylline every 8 hours for the usual patient (one
# compartment, first-order absorption, V = 0.45 L/kg x 70 kg, ka = 2 per hour;
# label values): half-life 8.7 h, 200 mg every 8 h (step 4 of the case study).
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

ta = np.linspace(0, 72, 2881)
ca = level(200, 8, 8.7, ta)
print(f"peaks {ca[ta < 8].max():.1f} (first dose) to {ca.max():.1f}")
np.savetxt(DATA / "theo_a.csv", np.c_[ta, ca], delimiter=",",
           header="t,c", comments="", fmt="%.4f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("8.7.1", 1, 1, size=(5.5, 3.4))
a.axhspan(10, 15, color=TEAL, alpha=0.12)
a.axhline(20, color=ORANGE, ls="--", lw=0.8)
a.plot(ta, ca, color=INK, lw=1.2)
a.set(xlabel="t (h)", ylabel="C (mg/L)")
left(a)
show(fig)
