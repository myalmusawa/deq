# Figure 2.1.6 -- the coffee field T' = -0.09 (T - 24) does not depend on t, so
# the curve of a cup poured at 70 is the curve of a cup poured at 88, shifted.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
Ta, k = 24.0, 0.09
f = lambda t, T: -k * (T - Ta)

# axes: t in [0, 21] drawn 9.4 cm wide, T in [20, 95] drawn 5.8 cm high
px, py, L = 9.4 / 21, 5.8 / 75, 0.28
tt, TT = np.meshgrid(np.arange(0.75, 21, 1.5), np.arange(26, 95, 6))
s = f(tt, TT)
n = np.hypot(px, py * s)
du, dv = L / n, L * s / n
np.savetxt(DATA / "shift_field.csv", np.c_[(tt - du / 2).ravel(), (TT - dv / 2).ravel(),
           du.ravel(), dv.ravel()], delimiter=",", header="t,T,u,v", comments="", fmt="%.5f")

t = np.linspace(0, 21, 211)
np.savetxt(DATA / "shift_curves.csv",
           np.c_[t, Ta + 64 * np.exp(-k * t), Ta + 46 * np.exp(-k * t)],
           delimiter=",", header="t,T88,T70", comments="", fmt="%.4f")

t70 = np.log(64 / 46) / k                    # when the first cup reaches 70
t50 = np.log(64 / 26) / k                    # when the first cup reaches 50
print(f"cup at 88 reaches 70 after {t70:.2f} min and 50 after {t50:.2f} min")
print(f"so from 70 to 50 it takes {t50 - t70:.2f} min")
print(f"cup poured at 70 reaches 50 after {np.log(46 / 26) / k:.2f} min")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.1.6", size=(6.4, 4))
field(ax, DATA / "shift_field.csv", color="0.65")
ax.axhline(24, color=ORANGE, ls="--", lw=1.6)
c = read(DATA / "shift_curves.csv")
ax.plot(c["t"], c["T88"], color=COFFEE, lw=2.2)
ax.plot(c["t"], c["T70"], color=TEAL, lw=1.8)
ax.plot([0, 10.01], [50, 50], color="0.55", ls=":", lw=1)
ax.plot([0, 3.67], [70, 70], color="0.55", ls=":", lw=1)
ax.annotate("", xy=(3.5, 73), xytext=(0.3, 73), arrowprops=dict(arrowstyle="->", color=INK, lw=1.4))
ax.text(1.9, 73.6, "$3.67$", fontsize=8, ha="center", va="bottom")
ax.annotate("", xy=(6.34, 45.5), xytext=(0, 45.5), arrowprops=dict(arrowstyle="|-|", color=TEAL))
ax.text(3.17, 44.8, "$6.34$", fontsize=8, ha="center", va="top")
ax.annotate("", xy=(10.01, 54.5), xytext=(3.67, 54.5), arrowprops=dict(arrowstyle="|-|", color=COFFEE))
ax.text(6.84, 55.2, "$6.34$", fontsize=8, ha="center", va="bottom")
ax.plot([0], [88], "o", color=COFFEE); ax.plot([0], [70], "o", color=TEAL); ax.plot([3.67], [70], "o", color=COFFEE, ms=4)
ax.set(xlim=(0, 21), ylim=(20, 95), xticks=range(0, 21, 5), yticks=[24, 50, 70, 88],
       xlabel="time $t$ (min)", ylabel="temperature $T$")
left(ax)
show(fig)
