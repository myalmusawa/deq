# Figure 1.1.3 -- average cooling rate against T - Ta, with the line through the origin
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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.1.3", size=(6.4, 4))
xx = np.array([0, 64])
ax.plot(xx, m * xx, color=TEAL, lw=1.6)
ax.plot(gap, rate, "o", color=COFFEE, ms=4.5)
ax.text(3, -3.3, f"line through the origin, slope = mean ratio $\\approx {m:.3f}$",
        color=TEAL, va="bottom", bbox=dict(fc="white", ec="none", pad=1))
ax.set(xlim=(0, 66), ylim=(-4.3, 0.3), xticks=range(0, 61, 10), yticks=range(-4, 1),
       xlabel="difference $T-T_a$ (degrees)", ylabel=r"rate $\Delta T/\Delta t$ (degrees per min)")
left(ax, grid=True)
show(fig)
