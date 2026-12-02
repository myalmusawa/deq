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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
# Figure 4.4.2: speed against distance fallen (left) and against time (right)
fig, ax = figure("4.4.2", 1, 2, size=(9.6, 3.8))
L, R = ax
vx = read(DATA / "rain_vx.csv")
xx = np.linspace(0, 5.62, 80)
L.plot(xx, np.sqrt(2 * 9.81 * xx), color=ORANGE, ls="--", lw=1.4)
for col, shade, d, y in (("v05", 0.45, "0.5", 2.06), ("v1", 0.65, "1", 4.03), ("v2", 0.85, "2", 6.49), ("v4", 1, "4", 8.83)):
    L.plot(vx["x"], vx[col], color=TEAL, alpha=shade, lw=1.8)
    L.text(30.3, y, f"${d}$", fontsize=8, va="center")
L.text(29.5, 9.4, "$d$", fontsize=8, va="bottom")
L.text(5.9, 10.3, "no air", color=ORANGE, fontsize=8, va="center")
L.set(xlim=(0, 30), ylim=(0, 10.5), xticks=range(0, 31, 10), yticks=range(0, 11, 2), xlabel="$x$", ylabel="$v$")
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
for x in ax:
    left(x)
show(fig)

# Figure 4.4.3: measured terminal speeds and the two drag laws (log-log)
fig, ax = figure("4.4.3", size=(6.4, 4.4))
law, m = read(DATA / "rain_laws.csv"), read(DATA / "rain_measured.csv")
ax.loglog(law["d"], law["stokes"], color=TEAL, ls="--", lw=1.8)
ax.loglog(law["d"], law["quad"], color=ORANGE, lw=1.8)
ax.loglog(m["diameter_mm"], m["v"], "o", color=INK, ms=3)
ax.text(0.33, 6, "linear drag (Stokes)", color=TEAL, ha="right", va="center")
ax.text(6.5, 13.5, "quadratic drag", color=ORANGE, ha="right", va="bottom")
ax.annotate("measured", xy=(1.02, 3.9), xytext=(1.15, 3.3), va="top", arrowprops=dict(arrowstyle="->", color="0.4"))
ax.plot([2, 2], [0.08, 6.49], color=ORANGE, ls=":", lw=1)
ax.text(1.85, 0.2, "calibration", color=ORANGE, fontsize=8, rotation=90, ha="right", va="bottom")
ax.set(xlim=(0.05, 7), ylim=(0.08, 30), xlabel="$d$", ylabel="$v_t$")
ax.set_xticks([0.1, 0.2, 0.5, 1, 2, 5], ["0.1", "0.2", "0.5", "1", "2", "5"])
ax.set_yticks([0.1, 0.3, 1, 3, 10, 30], ["0.1", "0.3", "1", "3", "10", "30"])
left(ax)
show(fig)
