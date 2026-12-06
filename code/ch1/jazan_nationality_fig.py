# Figure 1.5.3 -- GASTAT's revised series for Jazan by nationality, Saudis and
# non-Saudis. Reads data/ch1/gastat_jazan_estimates.csv.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
est = np.loadtxt(DATA / "gastat_jazan_estimates.csv", delimiter=",")
np.savetxt(DATA / "jazan_nationality.csv",
           np.c_[est[:, 0], est[:, 2] / 1e3, est[:, 3] / 1e3],
           delimiter=",", header="year,S,N", comments="", fmt="%.3f")
print(f"{int(est[0, 0])}: Saudis {est[0, 2]:.0f}, non-Saudis {est[0, 3]:.0f}; "
      f"{int(est[-1, 0])}: Saudis {est[-1, 2]:.0f}, non-Saudis {est[-1, 3]:.0f}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.5.3", size=(6.4, 4))
nat = read(DATA / "jazan_nationality.csv")
ax.axvline(2016, color="0.75", ls="--", lw=0.8)
ax.plot(nat["year"], nat["S"], "-o", color=TEAL, ms=3.5, lw=1.6)
ax.plot(nat["year"], nat["N"], "-s", color=ORANGE, ms=3.5, lw=1.6)
ax.text(2015.6, 880, "Saudis", color=TEAL, ha="right", va="bottom")
ax.text(2019.5, 345, "non-Saudis", color=ORANGE, ha="center", va="top")
ax.set(xlim=(2009.5, 2022.5), ylim=(200, 1100), xticks=[2010, 2013, 2016, 2019, 2022],
       yticks=range(200, 1001, 200), xlabel="year", ylabel="population (thousands)")
left(ax)
show(fig)
