# Figure 4.1.3 (illustrative values)
# left:  Example 4.1.1, refilling the mixing tank after maintenance.
#   plan A: 1000 m^3 of fresh water, then seawater (40 kg/m^3) in and out at 5 m^3/min:
#           c = 40 (1 - e^(-t/200)).
#   plan B: 200 m^3 of fresh water; seawater enters at 5 m^3/min with the outlet closed until the
#           tank is full (t = 160): V c' = 5 (40 - c) gives c = 200 t / (200 + 5 t);
#           afterwards c = 40 - (40 - c(160)) e^(-(t - 160)/200).
# right: Example 4.1.2, a drug with half-life 8 h, volume of distribution 35 L, target 10 mg/L.
#   C' = (C_inf - C) / tau,  tau = 1/k = 8 / ln 2,  infusion R = k V C_inf.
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

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, [
        "drug_large.csv", "drug_none.csv", "drug_right.csv",
        "maint_A.csv", "maint_B.csv"])
