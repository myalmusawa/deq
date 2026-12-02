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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
F = read(DATA / "c14_fraction.csv")
# Figure 4.2.1: the fraction left, on a log scale (left) and in half-lives (right)
fig, ax = figure("4.2.1", 1, 2, size=(9.4, 3.8))
L, R = ax
L.axvspan(38000, 50000, ymax=np.log(0.0062 / 0.001) / np.log(1.3 / 0.001), color="#E7E4D8", lw=0)
L.semilogy(F["t"], F["F"], color=TEAL, lw=2)
L.text(44000, 0.00102, "near the limit\nof measurement", fontsize=7, ha="center", va="bottom")
L.set(xlim=(0, 50000), ylim=(0.001, 1.3), xticks=range(0, 50001, 10000), xticklabels=["0", "10", "20", "30", "40", "50"],
      xlabel="thousand years", ylabel="$F$")
T = 5730
for k in (1, 2, 3):
    R.plot([k * T, k * T, 0], [0, 0.5**k, 0.5**k], color="0.7", ls=":", lw=1)
keep = F["t"] <= 30000
R.plot(F["t"][keep], F["F"][keep], color=TEAL, lw=2)
R.plot([0, 4844, 4844], [0.5566, 0.5566, 0], color=ORANGE, ls="--", lw=1.2)
R.plot([4844], [0.5566], "o", color=ORANGE, ms=4)
R.text(5000, 0.566, "$F\\approx0.557,\\ \\ t\\approx4844$", color=ORANGE, fontsize=8, va="bottom")
R.set(xlim=(0, 30000), ylim=(0, 1.08), xticks=[0, T, 2 * T, 3 * T, 4 * T], xticklabels=["0", "$T$", "$2T$", "$3T$", "$4T$"],
      yticks=[0, 0.125, 0.25, 0.5, 1], yticklabels=["0", "1/8", "1/4", "1/2", "1"], xlabel="$t$", ylabel="$F$")
for x in ax:
    left(x)
show(fig)

# Figure 4.2.2: ages from radiocarbon against known ages (Libby's checks)
fig, ax = figure("4.2.2", size=(5.6, 4.4))
d = read(DATA / "libby_found.csv")
ax.plot([0, 5500], [0, 5500], color="0.6", ls="--", lw=1)
ax.errorbar(d["known"], d["found"], xerr=d["known_err"], yerr=d["found_err"], fmt="o", color=TEAL, ms=4,
            ecolor=TEAL, elinewidth=0.8, capsize=0)
ax.text(1450, 1020, "tree rings", color=ORANGE, fontsize=8, va="top")
ax.text(5300, 5250, "perfect agreement", color="0.5", fontsize=8, ha="right", va="bottom", rotation=37)
ax.set(xlim=(0, 5500), ylim=(0, 5500), xticks=range(0, 5001, 1000), yticks=range(0, 5001, 1000),
       xlabel="known age", ylabel="computed age")
left(ax)
show(fig)
