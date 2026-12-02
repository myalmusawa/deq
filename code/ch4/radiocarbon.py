# Figures 4.2.1 and 4.2.2, and the numbers of Section 4.2.
#  - fraction of carbon-14 left, F = e^(-t/tau), tau = 5730 / ln 2 (half-life 5730 +- 40, Godwin 1962);
#  - charcoal from a Farasan shell midden, conventional radiocarbon age 4707 +- 31 (Hausmann et al. 2019, OxA-28385);
#  - ages found by Arnold and Libby (1949) for wood of known age (data/ch4/arnold_libby_1949.csv),
#    recomputed with their constants: living wood 12.5 counts/min per gram, half-life 5720 years.
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "ch4"
ln2 = np.log(2)
tau = 5730 / ln2

t = np.linspace(0, 50000, 1001)
np.savetxt(DATA / "c14_fraction.csv", np.c_[t, np.exp(-t / tau)], delimiter=",", header="t,F",
           comments="", fmt="%.6g")
F = np.exp(-4707 / (5568 / ln2))                 # the laboratory uses the Libby half-life
print(f"Farasan charcoal: F = {F:.4f} +- {F * 31 / (5568 / ln2):.4f};"
      f" with half-life 5730 the age is {tau * np.log(1 / F):.0f} +- {tau * 31 / (5568 / ln2):.0f}")
print(f"F after 50000 years: {np.exp(-50000 / tau):.4f};  after 55000: {np.exp(-55000 / tau):.4f}")
Ft = np.exp(-40000 / tau)
Fm = 0.99 * Ft + 0.01
print(f"40000-year sample with 1% modern carbon: F {Ft:.4f} -> {Fm:.4f}, apparent age"
      f" {tau * np.log(1 / Fm):.0f};  ceiling {tau * np.log(100):.0f}")
print(f"bacteria doubling every 20 min: after 10 h {2**30:.3g} cells; after 48 h {2.0**144:.3g}"
      f" cells, {2.0**144 * 1e-15:.3g} kg = {2.0**144 * 1e-15 / 5.97e24:.0f} Earth masses")

d = pd.read_csv(DATA / "arnold_libby_1949.csv", comment="#")
tauL = 5720 / ln2
found = tauL * np.log(12.5 / d["activity"])
err = tauL * d["activity_err"] / d["activity"]
np.savetxt(DATA / "libby_found.csv", np.c_[d["known_age"], d["known_err"], found, err],
           delimiter=",", header="known,known_err,found,found_err", comments="", fmt="%.1f")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["c14_fraction.csv", "libby_found.csv"])
