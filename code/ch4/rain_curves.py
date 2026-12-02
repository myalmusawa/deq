# Figures 4.4.2 and 4.4.3 and the numbers of Examples 4.4.1-4.4.3.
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

# Figure 4.4.3: the two laws on a log grid of diameters
Cd = 4 * rho_w * g * 0.002 / (3 * rho_a * vt[2.0]**2)
dm = np.geomspace(0.05, 7, 200)
stokes = rho_w * g * (dm / 1000)**2 / (18 * mu)
quad = np.sqrt(4 * rho_w * g * (dm / 1000) / (3 * Cd * rho_a))
pd.DataFrame({"d": dm, "stokes": stokes, "quad": quad}).to_csv(
    DATA / "rain_laws.csv", index=False, float_format="%.5g")
print(f"Cd fitted to the 2 mm drop: {Cd:.3f}")

# Figure 4.4.2, left: speed against distance fallen
x = np.linspace(0, 30, 301)
cols = {"x": x}
for D in [0.5, 1.0, 2.0, 4.0]:
    cols["v" + f"{D:g}".replace(".", "")] = vt[D] * np.sqrt(1 - np.exp(-2 * g * x / vt[D]**2))
pd.DataFrame(cols).to_csv(DATA / "rain_vx.csv", index=False, float_format="%.4f")

# Figure 4.4.2, right: a 1 mm drop from rest and a 1 mm fragment at 9.17 m/s
t = np.linspace(0, 2, 401)
w, v0 = vt[1.0], vt[5.8]
s0 = np.arctanh(w / v0)                  # coth(s0) = v0 / w
pd.DataFrame({"t": t, "rest": w * np.tanh(g * t / w),
              "frag": w / np.tanh(g * t / w + s0),
              "lin": w * (1 - np.exp(-g * t / w))}).to_csv(
    DATA / "rain_vt.csv", index=False, float_format="%.4f")

# Example 4.4.1: a drizzle droplet, 0.078 mm, Stokes drag
d = 0.078e-3
v1 = rho_w * g * d**2 / (18 * mu)
tau = v1 / g
t99 = tau * np.log(100)
x99 = v1 * tau * (np.log(100) - 0.99)
print(f"Ex 1: Stokes vt = {v1:.4f} m/s (measured {vt[0.078]}), tau = {tau * 1000:.1f} ms,"
      f" 99% after {t99 * 1000:.0f} ms and {x99 * 100:.2f} cm,"
      f" Re = {rho_a * v1 * d / mu:.2f}")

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

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, [
        "rain_laws.csv", "rain_measured.csv", "rain_vt.csv",
        "rain_vx.csv"])
