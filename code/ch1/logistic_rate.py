# Figure 1.4.4 -- natural growth g(P) = r P (1 - P/K) of the fish stock against constant harvests h.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

r, K = 0.5, 1000.0                       # per year, tonnes (illustrative values)
P = np.linspace(0, K, 201)
np.savetxt(DATA / "logistic_rate.csv", np.c_[P, r * P * (1 - P / K)],
           delimiter=",", header="P,g", comments="", fmt="%.4f")

# equilibria where g(P) = h, i.e. P = K/2 +- sqrt(K^2/4 - h K / r)
rows = []
for h in (100.0, 125.0):
    d = np.sqrt(K**2 / 4 - h * K / r)
    rows += [(K / 2 - d, h), (K / 2 + d, h)]
np.savetxt(DATA / "harvest_points.csv", np.array(rows),
           delimiter=",", header="P,h", comments="", fmt="%.3f")
print("max growth", r * K / 4, "at P =", K / 2)
print("equilibria for h = 100:", [round(float(p), 1) for p, h in rows[:2]])

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.4.4", size=(6.4, 4))
g = read(DATA / "logistic_rate.csv")
ax.plot(g["P"], g["g"], color=FISH, lw=2.2)
for h, colour, ls in ((150, "0.5", "--"), (125, ORANGE, "-"), (100, BLUE, "-")):
    ax.plot([0, 1000], [h, h], color=colour, ls=ls, lw=1.4)
    ax.text(1010, h, f"$h={h}$", color=colour, va="center")
pts = read(DATA / "harvest_points.csv")
ax.plot(pts["P"], pts["h"], "o", color=INK, ms=4.5)
ax.text(905, 62, "$g(P)$", color=FISH, va="center")
ax.plot([500, 500], [0, 125], color="0.5", ls=":", lw=1)
ax.set(xlim=(0, 1080), ylim=(0, 170), xticks=[0, 250, 500, 750, 1000], yticks=[0, 50, 100, 125, 150],
       xlabel="stock $P$ (tonnes)", ylabel="tonnes/year")
left(ax)
show(fig)
