# Figure 5.1.2 -- D'Ancona's figures from the fish market of Fiume: the share of predatory fish
# in the catch rose while the war cut fishing, and fell again after it (source data, see the CSV).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
rows = [l.split(",") for l in (DATA / "dancona_fiume.csv").read_text().splitlines()
        if l and not l.startswith(("#", "year"))]
year = np.array([int(r[0]) for r in rows])
pct = np.array([float(r[1]) for r in rows])

war = (year >= 1915) & (year <= 1918)
after = year >= 1920
print("year percent:", "  ".join(f"{y}:{p:.1f}" for y, p in zip(year, pct)))
print(f"1914 (first year): {pct[0]:.1f}%")
print(f"war years 1915-1918: mean {pct[war].mean():.1f}%, largest {pct[war].max():.1f}% in "
      f"{year[war][np.argmax(pct[war])]}")
print(f"1920-1923: mean {pct[after].mean():.1f}%")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.1.2", size=(6.8, 3.6))
ax.axvspan(1914.5, 1918.5, color=ORANGE, alpha=0.12, lw=0)
ax.text(1914.6, 39.5, "war years: little fishing", color=ORANGE, fontsize=8, va="top")
ax.bar(year, pct, width=0.6, color=TEAL)
for y, p in zip(year, pct):
    ax.text(y, p + 0.6, f"{p:.1f}", ha="center", fontsize=7)
ax.set(xlim=(1913.3, 1923.7), ylim=(0, 40), xticks=year, yticks=range(0, 41, 10),
       ylabel="predators in the catch (%)")
ax.tick_params(axis="x", labelsize=8)
left(ax)
show(fig)
