# Figure 4.2.2 -- ages found by Arnold and Libby (1949) for wood of known age
# (data/ch4/arnold_libby_1949.csv), recomputed with their constants: living
# wood 12.5 counts/min per gram, half-life 5720 years.
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "ch4"
ln2 = np.log(2)
tau = 5730 / ln2

d = pd.read_csv(DATA / "arnold_libby_1949.csv", comment="#")
tauL = 5720 / ln2
found = tauL * np.log(12.5 / d["activity"])
err = tauL * d["activity_err"] / d["activity"]
np.savetxt(DATA / "libby_found.csv", np.c_[d["known_age"], d["known_err"], found, err],
           delimiter=",", header="known,known_err,found,found_err", comments="", fmt="%.1f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
# Figure 4.2.2: ages from radiocarbon against known ages (Libby's checks)
fig, ax = figure("4.2.2", size=(5.6, 4.4))
d = read(DATA / "libby_found.csv")
ax.plot([0, 5500], [0, 5500], color="0.6", ls="--", lw=1)
ax.errorbar(d["known"], d["found"], xerr=d["known_err"], yerr=d["found_err"], fmt="o", color=TEAL, ms=4,
            ecolor=TEAL, elinewidth=0.8, capsize=0)
ax.text(1450, 1020, "tree rings", color=ORANGE, fontsize=8, va="top")
ax.text(5300, 5250, "perfect agreement", color="0.5", fontsize=8, ha="right", va="bottom", rotation=37)
ax.set(xlim=(0, 5500), ylim=(0, 5500), xticks=range(0, 5001, 1000), yticks=range(0, 5001, 1000),
       xlabel="known age", ylabel="computed age")
left(ax)
show(fig)
