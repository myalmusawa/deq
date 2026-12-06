# Figure 4.4.3 and the numbers of Example 4.4.3 -- a 1 mm drop from rest and
# a 1 mm fragment of a broken drop leaving at 9.17 m/s, with quadratic drag
# and the measured terminal speed, and the linear law with the same vt;
# then the two laws compared for the largest drop.
# Quadratic drag with the measured terminal speed vt:  v' = g (1 - v^2/vt^2), so that
#   from rest:            v = vt tanh(g t / vt),   v^2 = vt^2 (1 - exp(-x / L)),  L = vt^2 / (2 g)
#   from above (v0 > vt): v = vt coth(g t / vt + s0),  coth s0 = v0 / vt
# Linear (Stokes) drag:   v' = (vt - v) / tau,  tau = vt / g.
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "ch4"
g, rho_w, rho_a, mu = 9.81, 998.0, 1.204, 1.81e-5

m = pd.read_csv(DATA / "gunn_kinzer_1949.csv", comment="#")
m["v"] = m.speed_cm_s / 100
m[["diameter_mm", "v"]].to_csv(DATA / "rain_measured.csv", index=False, float_format="%.3f")
vt = dict(zip(m.diameter_mm.round(3), m.v))

# a 1 mm drop from rest and a 1 mm fragment at 9.17 m/s
t = np.linspace(0, 2, 401)
w, v0 = vt[1.0], vt[5.8]
s0 = np.arctanh(w / v0)                  # coth(s0) = v0 / w
pd.DataFrame({"t": t, "rest": w * np.tanh(g * t / w),
              "frag": w / np.tanh(g * t / w + s0),
              "lin": w * (1 - np.exp(-g * t / w))}).to_csv(
    DATA / "rain_vt.csv", index=False, float_format="%.4f")

# Example 4.4.3: a 1 mm fragment leaving at the speed of a 5.8 mm drop
r = v0 / w
s1 = np.arctanh(1 / 1.01)                  # coth = 1.01
t1 = (s1 - s0) * w / g
L1 = w**2 / (2 * g)
x1 = L1 * np.log((v0**2 - w**2) / (0.0201 * w**2))
print(f"Ex 3: v0/vt = {r:.4f}, s0 = {s0:.4f}, within 1% after {t1:.3f} s"
      f" and {x1:.2f} m (L = {L1:.3f} m)")

# The largest drop, 5.8 mm: distance to 99% (quadratic) and with a linear law of the same vt
w5 = vt[5.8]
print(f"5.8 mm: vt^2/g = {w5**2 / g:.2f} m; 99% after {w5**2 / (2 * g) * np.log(1 / (1 - 0.99**2)):.1f} m"
      f" (quadratic), {w5**2 / g * (np.log(100) - 0.99):.1f} m (linear); 95% after"
      f" {w5**2 / (2 * g) * np.log(1 / (1 - 0.95**2)):.1f} m (quadratic)")
print(f"model comparison, s at 99%: linear {np.log(100):.3f}, quadratic {np.arctanh(0.99):.3f}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, R = figure("4.4.3", 1, 1, size=(5.5, 3.8))
vt = read(DATA / "rain_vt.csv")
R.axhline(4.03, color="0.75", ls=":", lw=1)
R.plot(vt["t"], vt["lin"], color=TEAL, alpha=0.6, ls="--", lw=1.4)
R.plot(vt["t"], vt["rest"], color=TEAL, lw=2)
R.plot(vt["t"], vt["frag"], color=ORANGE, lw=2)
R.text(0.28, 6.3, "a fragment of a broken drop", color=ORANGE, fontsize=8, va="bottom")
R.text(0.45, 2.6, "from rest", color=TEAL, fontsize=8, va="top")
# the phase line of the speed beside the graph: 4.03 attracts from both sides
R.plot([2.22, 2.22], [0, 10], color="0.5", lw=1, clip_on=False)
R.plot([2.22], [4.03], "o", color=INK, ms=4, clip_on=False)
for a, b in ((1.2, 3.0), (8.6, 5.1)):
    R.annotate("", xy=(2.22, b), xytext=(2.22, a), annotation_clip=False,
               arrowprops=dict(arrowstyle="->", color=INK, lw=1.4))
R.set(xlim=(0, 2), ylim=(0, 10), xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 4.03, 9.17], xlabel="$t$", ylabel="$v$")
left(R)
show(fig)
