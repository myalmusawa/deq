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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("3.4.1", size=(6.4, 4.4))
ax.axvspan(0, 1, color=TEAL, alpha=0.06, lw=0)
ax.axvline(1, color="0.55", lw=1)
d = read(DATA / "pursuit.csv")
for col, colour, alpha, (x0, y0), name in (
        ("k25", FISH, 0.55, (0.70, 0.115), "1/4"), ("k50", FISH, 1, (0.40, 0.215), "1/2"),
        ("k75", ORANGE, 1, (0.27, 0.33), "3/4"), ("k100", EPID, 1, (0.20, 0.53), "1")):
    ax.plot(d["x"], d[col], color=colour, alpha=alpha, lw=2)
    ax.text(x0, y0, f"$k={name}$", color=colour, fontsize=8, ha="center", va="center")
ax.plot([0], [0], "o", color=INK, ms=4)
ax.text(0.02, -0.01, "mooring", fontsize=8, va="top")
ax.plot([1], [0], "o", color=INK, ms=4)
ax.text(1.02, 0.02, "start", fontsize=8, va="bottom")
ax.annotate("", xy=(1.06, 0.42), xytext=(1.06, 0.18), arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4))
ax.text(1.08, 0.30, "current", color=TEAL, fontsize=8, va="center")
ax.set(xlim=(0, 1.12), ylim=(0, 0.62), xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
       xlabel="$x$ (km)", ylabel="$y$ (km)")
left(ax)
show(fig)
