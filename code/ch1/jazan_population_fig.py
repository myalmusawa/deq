# Figures 1.5.1, 1.5.2, 1.5.3 -- Jazan censuses, the Malthus forecast, and GASTAT's revised series.
# Reads the source files data/ch1/gastat_jazan_census.csv and gastat_jazan_estimates.csv.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
cen = np.loadtxt(DATA / "gastat_jazan_census.csv", delimiter=",")
est = np.loadtxt(DATA / "gastat_jazan_estimates.csv", delimiter=",")

np.savetxt(DATA / "jazan_census.csv", np.c_[cen[:, 0], cen[:, 1] / 1e6],
           delimiter=",", header="year,P", comments="", fmt="%.6f")
np.savetxt(DATA / "jazan_revised.csv", np.c_[est[:, 0], est[:, 1] / 1e6],
           delimiter=",", header="year,P", comments="", fmt="%.6f")
np.savetxt(DATA / "jazan_nationality.csv", np.c_[est[:, 0], est[:, 2] / 1e3, est[:, 3] / 1e3],
           delimiter=",", header="year,S,N", comments="", fmt="%.3f")

(y0, p0), (y1, p1), (y2, p2) = cen[:, :2]
r = np.log(p1 / p0) / (y1 - y0)
t = np.linspace(2004, 2024, 81)
np.savetxt(DATA / "jazan_malthus.csv", np.c_[t, p0 * np.exp(r * (t - y0)) / 1e6],
           delimiter=",", header="year,P", comments="", fmt="%.6f")
print(f"forecast 2022 = {p0 * np.exp(r * (y2 - y0)) / 1e6:.4f} million")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
census, malthus = read(DATA / "jazan_census.csv"), read(DATA / "jazan_malthus.csv")
# Figure 1.5.1: Malthus fitted to the 2004 and 2010 censuses, against the 2022 census
fig, ax = figure("1.5.1", size=(6.4, 4))
before = malthus["year"] <= 2010
ax.plot(malthus["year"][before], malthus["P"][before], color=EPID, lw=2)
ax.plot(malthus["year"][~before], malthus["P"][~before], color=EPID, lw=2, ls="--")
ax.plot(census["year"], census["P"], "o", color=TEAL, ms=6)
p22 = malthus["P"][np.argmin(abs(malthus["year"] - 2022))]
ax.plot([2022], [p22], "o", color=EPID, ms=5)
ax.annotate("", xy=(2022.6, 1.405), xytext=(2022.6, p22), arrowprops=dict(arrowstyle="<->", color="0.45"))
ax.text(2022.8, 1.62, f"{p22 / census['P'][-1] - 1:.0%}", va="center")
ax.text(2021.6, 1.86, f"{p22:.2f}", color=EPID, ha="right", va="center")
ax.text(2022, 1.38, f"{census['P'][-1]:.2f}", color=TEAL, ha="center", va="top")
ax.set(xlim=(2002, 2025), ylim=(1.0, 2.0), xticks=[2004, 2010, 2016, 2022],
       yticks=np.arange(1.0, 2.01, 0.2), xlabel="year", ylabel="population (millions)")
left(ax)
show(fig)

# Figure 1.5.2: the revised estimates against the censuses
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

# Figure 1.5.3: Saudis and non-Saudis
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
