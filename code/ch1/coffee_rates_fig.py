# Figure 1.1.2 -- average cooling rate against T - Ta, with the line through the origin
# whose slope is the MEAN of the ratios (not a least-squares slope; that comes in 4.5).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
t, T = np.loadtxt(DATA / "coffee_readings.csv", delimiter=",", skiprows=1, unpack=True)
Ta = float((DATA / "coffee_room.txt").read_text())   # written by coffee_data.py
rate = np.diff(T) / np.diff(t)
gap = (T[:-1] + T[1:]) / 2 - Ta
m = (rate / gap).mean()
np.savetxt(DATA / "coffee_rates.csv", np.c_[gap, rate, m * gap],
           delimiter=",", header="gap,rate,fit", comments="", fmt="%.4f")
print("mean ratio", round(m, 4), " least-squares slope through 0:",
      round((gap @ rate) / (gap @ gap), 4))

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["coffee_rates.csv"])
