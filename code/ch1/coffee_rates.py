from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parents[2] / "data"   # the book's data folder
t, T = np.loadtxt(DATA / "ch1/coffee_readings.csv", delimiter=",",
                 skiprows=1, unpack=True)
Ta = 21.7                              # room temperature (71 F)

rate = np.diff(T) / np.diff(t)         # average rate on each interval
gap = (T[:-1] + T[1:]) / 2 - Ta        # mean of T - Ta on the interval
ratio = rate / gap

print("  T-Ta    rate    ratio")       # spaces align the columns below
for g, r, q in zip(gap, rate, ratio):
    print(f"{g:6.2f} {r:7.3f} {q:8.4f}")
print("mean ratio:", round(ratio.mean(), 4))
