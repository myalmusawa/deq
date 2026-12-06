# Figure 4.1.4 -- Example 4.1.2, a drug with half-life 8 h, volume of
# distribution 35 L, target 10 mg/L (illustrative values):
#   C' = (C_inf - C) / tau,  tau = 1/k = 8 / ln 2,  infusion R = k V C_inf,
# with no loading dose, the right one (350 mg) and a larger one (525 mg).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch4"
DATA.mkdir(parents=True, exist_ok=True)

half, V, target = 8.0, 35.0, 10.0
k = np.log(2) / half
R = k * V * target
print(f"k = {k:.4f} per hour, tau = {1 / k:.2f} h, 3 tau = {3 / k:.1f} h = {3 / np.log(2):.2f} half-lives")
print(f"infusion rate R = {R:.1f} mg/h, loading dose V C = {V * target:.0f} mg")
print(f"infusion alone after 24 h: {target * (1 - np.exp(-k * 24)):.2f} mg/L")
th = np.linspace(0, 48, 481)
for load, name in ((0, "none"), (350, "right"), (525, "large")):
    C = target + (load / V - target) * np.exp(-k * th)
    np.savetxt(DATA / f"drug_{name}.csv", np.c_[th, C], delimiter=",", header="t,C", comments="",
               fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, L = figure("4.1.4", 1, 1, size=(5.5, 3.8))
L.axhline(10, color="0.7", ls="--", lw=1)
for name, colour, ls, alpha in (("none", TEAL, "-", 1), ("right", ORANGE, "-", 1),
                                ("large", TEAL, "--", 0.55)):
    d = read(DATA / f"drug_{name}.csv")
    L.plot(d["t"], d["C"], color=colour, ls=ls, alpha=alpha, lw=2)
L.text(9, 5.4, "infusion, no loading dose", color=TEAL, fontsize=8, va="top")
L.text(36, 10.15, "dose 350 mg", color=ORANGE, fontsize=8, ha="center",
       va="bottom")
L.text(2.5, 14.2, "dose 525 mg", color=TEAL, alpha=0.7, fontsize=8, va="bottom")
L.plot([24], [8.75], "o", color=TEAL, ms=3.5)
L.text(24.3, 8.6, "$8.75$", color=TEAL, fontsize=8, va="top")
L.set(xlim=(0, 48), ylim=(0, 16), xticks=range(0, 49, 8), yticks=[0, 5, 10, 15],
      xlabel="$t$", ylabel="$C$")
left(L)
show(fig)
