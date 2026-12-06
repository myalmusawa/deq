# Figure 1.5.2 -- GASTAT's revised series for Jazan against the censuses.
# Reads data/ch1/gastat_jazan_census.csv and gastat_jazan_estimates.csv.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
cen = np.loadtxt(DATA / "gastat_jazan_census.csv", delimiter=",")
est = np.loadtxt(DATA / "gastat_jazan_estimates.csv", delimiter=",")
np.savetxt(DATA / "jazan_census.csv", np.c_[cen[:, 0], cen[:, 1] / 1e6],
           delimiter=",", header="year,P", comments="", fmt="%.6f")
np.savetxt(DATA / "jazan_revised.csv", np.c_[est[:, 0], est[:, 1] / 1e6],
           delimiter=",", header="year,P", comments="", fmt="%.6f")
print(f"2010: census {cen[1, 1]:.0f}, revised {est[0, 1]:.0f}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
census = read(DATA / "jazan_census.csv")
fig, ax = figure("1.5.2", size=(6.4, 4))
rev = read(DATA / "jazan_revised.csv")
ax.plot(rev["year"], rev["P"], "-o", color="0.5", mfc="white", ms=4, lw=1.4)
ax.plot(census["year"], census["P"], "o", color=TEAL, ms=6)
ax.annotate("", xy=(2010, rev["P"][0] + 0.007), xytext=(2010, census["P"][1] - 0.009),
            arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=1.5))
ax.set(xlim=(2002, 2024), ylim=(1.0, 1.5), xticks=[2004, 2010, 2016, 2022],
       yticks=np.arange(1.0, 1.51, 0.1), xlabel="year", ylabel="population (millions)")
left(ax)
show(fig)

