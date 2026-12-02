# Figure 1.2.4 -- members of the family T = Ta + C exp(-k t) of Newton's law of cooling.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

Ta, k = 24.0, 0.09                     # room temperature, rate (1/min)
C_VALUES = [64, 40, 16, 0, -10, -19]   # 64: our cup (88 C), -19: juice from the fridge (5 C)

t = np.linspace(0, 30, 121)
cols = [Ta + C * np.exp(-k * t) for C in C_VALUES]

header = "t," + ",".join(f"C{C}".replace("-", "m") for C in C_VALUES)
np.savetxt(DATA / "coffee_family.csv", np.c_[t, *cols], delimiter=",",
           header=header, comments="", fmt="%.4f")
print(header)

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
d = read(DATA / "coffee_family.csv")
fig, ax = figure("1.2.4", size=(6.4, 4))
for col in ("C40", "C16", "Cm10"):
    ax.plot(d["t"], d[col], color="0.6", lw=1.4)
ax.plot(d["t"], d["C64"], color=COFFEE, lw=2.2)
ax.plot(d["t"], d["Cm19"], color=BLUE, lw=2.2)
ax.plot(d["t"], d["C0"], color=ORANGE, lw=2.2, ls="--")
ax.text(3, 78, "our cup: $C=64$", color=COFFEE, va="bottom")
ax.text(13, 9, "juice can: $C=-19$", color=BLUE, va="top", bbox=dict(fc="white", ec="none", pad=1))
ax.text(30.3, 24, "$C=0$", color=ORANGE, va="center")
ax.set(xlim=(0, 31), ylim=(0, 95), xticks=range(0, 31, 5), yticks=range(0, 81, 20),
       xlabel="time $t$ (min)", ylabel="temperature $T$")
left(ax, grid=True)
show(fig)
