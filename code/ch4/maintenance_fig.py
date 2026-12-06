# Figure 4.1.3 -- Example 4.1.1, refilling the mixing tank after maintenance
# (illustrative values).
#   plan A: 1000 m^3 of fresh water, then seawater (40 kg/m^3) in and out at
#           5 m^3/min: c = 40 (1 - e^(-t/200)).
#   plan B: 200 m^3 of fresh water; seawater enters at 5 m^3/min with the outlet
#           closed until the tank is full (t = 160): V c' = 5 (40 - c) gives
#           c = 200 t / (200 + 5 t); afterwards c = 40 - (40 - c(160)) e^(-(t - 160)/200).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch4"
DATA.mkdir(parents=True, exist_ok=True)

t = np.linspace(0, 900, 451)
cA = 40 * (1 - np.exp(-t / 200))
c160 = 200 * 160 / (200 + 5 * 160)
cB = np.where(t <= 160, 200 * t / (200 + 5 * t), 40 - (40 - c160) * np.exp(-(t - 160) / 200))
np.savetxt(DATA / "maint_A.csv", np.c_[t, cA], delimiter=",", header="t,c", comments="", fmt="%.5f")
np.savetxt(DATA / "maint_B.csv", np.c_[t, cB], delimiter=",", header="t,c", comments="", fmt="%.5f")
tA, tB = 200 * np.log(40), 160 + 200 * np.log(40 - c160)
print(f"c(160) in plan B = {c160:.2f};  39 kg/m^3 reached: plan A {tA:.1f} min, plan B {tB:.1f} min,"
      f" saving {tA - tB:.1f} min")
print(f"rate just before and after t = 160 in plan B: {5 * (40 - c160) / 1000:.4f}, {(40 - c160) / 200:.4f}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, R = figure("4.1.3", 1, 1, size=(5.5, 3.8))
R.axhline(39, color="0.7", ls="--", lw=1)
a, b = read(DATA / "maint_A.csv"), read(DATA / "maint_B.csv")
R.plot(a["t"], a["c"], color=TANK, alpha=0.55, lw=1.8)
R.plot(b["t"], b["c"], color=TANK, lw=2)
for x0, y0 in ((160, 32), (575.9, 39), (737.8, 39)):
    R.plot([x0, x0], [0, y0], color="0.6", ls=":", lw=1)
R.text(150, 33.2, "(b)", color=TANK, ha="right", va="bottom")
R.text(300, 29, "(a)", color=TANK, alpha=0.7, va="top")
R.set(xlim=(0, 900), ylim=(0, 43), xticks=[0, 160, 576, 738],
      yticks=[0, 20, 32, 39], xlabel="$t$", ylabel="$c$")
left(R)
show(fig)
