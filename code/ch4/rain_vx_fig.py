# Figure 4.4.2 and the numbers of Example 4.4.2 -- a falling drop with
# quadratic drag and the measured terminal speed vt (Gunn and Kinzer 1949):
# speed against distance fallen for d = 0.5, 1, 2, 4 mm.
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

# speed against distance fallen
x = np.linspace(0, 30, 301)
cols = {"x": x}
for D in [0.5, 1.0, 2.0, 4.0]:
    cols["v" + f"{D:g}".replace(".", "")] = vt[D] * np.sqrt(1 - np.exp(-2 * g * x / vt[D]**2))
pd.DataFrame(cols).to_csv(DATA / "rain_vx.csv", index=False, float_format="%.4f")

# Example 4.4.2: a 2 mm drop from a cloud 1000 m up
w2 = vt[2.0]
L = w2**2 / (2 * g)
print(f"Ex 2: vt = {w2} m/s = {w2 * 3.6:.1f} km/h, vt/g = {w2 / g:.4f} s, L = {L:.3f} m")
print(f"      99%: s = {np.arctanh(0.99):.3f}, t = {np.arctanh(0.99) * w2 / g:.2f} s,"
      f" x = {L * np.log(1 / (1 - 0.99**2)):.2f} m")
H = 1000.0
T = (H + (w2**2 / g) * np.log(2)) / w2    # x = (vt^2/g) ln cosh(g t/vt) ~ vt t - (vt^2/g) ln 2
print(f"      fall from {H:.0f} m: {T:.1f} s = {T / 60:.2f} min;"
      f" check x(T) = {(w2**2 / g) * np.log(np.cosh(g * T / w2)):.2f} m")
vv = np.sqrt(2 * g * H)
print(f"      no air: {vv:.2f} m/s = {vv * 3.6:.0f} km/h in {np.sqrt(2 * H / g):.1f} s,"
      f" energy ratio {(vv / w2)**2:.0f}, momentum ratio {vv / w2:.1f}")
mass = np.pi / 6 * 0.002**3 * rho_w
print(f"      mass {mass * 1e6:.2f} mg, KE at vt {0.5 * mass * w2**2 * 1e6:.1f} microJ,"
      f" KE without air {0.5 * mass * vv**2 * 1000:.1f} mJ")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, L = figure("4.4.2", 1, 1, size=(5.5, 3.8))
vx = read(DATA / "rain_vx.csv")
xx = np.linspace(0, 5.62, 80)
L.plot(xx, np.sqrt(2 * 9.81 * xx), color=ORANGE, ls="--", lw=1.4)
for col, shade, d, y in (("v05", 0.45, "0.5", 2.06), ("v1", 0.65, "1", 4.03), ("v2", 0.85, "2", 6.49), ("v4", 1, "4", 8.83)):
    L.plot(vx["x"], vx[col], color=TEAL, alpha=shade, lw=1.8)
    L.text(30.3, y, f"${d}$", fontsize=8, va="center")
L.text(29.5, 9.4, "$d$", fontsize=8, va="bottom")
L.text(5.9, 10.3, "no air", color=ORANGE, fontsize=8, va="center")
L.set(xlim=(0, 30), ylim=(0, 10.5), xticks=range(0, 31, 10),
      yticks=range(0, 11, 2), xlabel="$x$", ylabel="$v$")
left(L)
show(fig)
