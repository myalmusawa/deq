# Figure 3.4.1 -- a boat crosses a channel of width a, always heading for the
# dock at the origin, while the current carries it in the +y direction.
# With k = (current speed) / (boat speed) the path is (Example 3.4.2)
#     y = (a / 2) [ (x/a)^(1-k) - (x/a)^(1+k) ],   0 < x <= a.
# Illustrative values: a = 1 km, boat 2 m/s in the water.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch3"
DATA.mkdir(parents=True, exist_ok=True)
a = 1.0                                        # km
x = a * np.linspace(1, 0, 401)[:-1] ** 2       # denser near the dock
cols = {}
for k in (0.25, 0.5, 0.75, 1.0):
    cols[f"k{int(100 * k)}"] = a / 2 * ((x / a) ** (1 - k) - (x / a) ** (1 + k))
x = np.append(x, 0.0)
for key in cols:                               # the limit at the dock bank
    cols[key] = np.append(cols[key], 0.5 * a if key == "k100" else 0.0)
np.savetxt(DATA / "pursuit.csv", np.c_[x, *cols.values()], delimiter=",",
           header="x," + ",".join(cols), comments="", fmt="%.5f")
s = 1 / 3                                      # where k = 1/2 drifts most
print(f"k = 0.5: largest drift {a / 2 * (s**0.5 - s**1.5) * 1000:.0f} m "
      f"at {s * a * 1000:.0f} m from the dock bank")
print(f"crossing time with k = 0.5: {1000 * 2 / (2**2 - 1**2) / 60:.1f} min")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["pursuit.csv"])
