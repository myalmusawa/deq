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

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, [
        "jazan_census.csv", "jazan_malthus.csv",
        "jazan_nationality.csv", "jazan_revised.csv"])
