# Figure 4.4.4 and the numbers of Example 4.4.1 -- the measured terminal
# speeds of water drops (Gunn and Kinzer 1949) against their diameter, with
# Stokes's law (linear drag) and the quadratic law calibrated on the 2 mm drop.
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

# the two laws on a log grid of diameters
Cd = 4 * rho_w * g * 0.002 / (3 * rho_a * vt[2.0]**2)
dm = np.geomspace(0.05, 7, 200)
stokes = rho_w * g * (dm / 1000)**2 / (18 * mu)
quad = np.sqrt(4 * rho_w * g * (dm / 1000) / (3 * Cd * rho_a))
pd.DataFrame({"d": dm, "stokes": stokes, "quad": quad}).to_csv(
    DATA / "rain_laws.csv", index=False, float_format="%.5g")
print(f"Cd fitted to the 2 mm drop: {Cd:.3f}")

# Example 4.4.1: a drizzle droplet, 0.078 mm, Stokes drag
d = 0.078e-3
v1 = rho_w * g * d**2 / (18 * mu)
tau = v1 / g
t99 = tau * np.log(100)
x99 = v1 * tau * (np.log(100) - 0.99)
print(f"Ex 1: Stokes vt = {v1:.4f} m/s (measured {vt[0.078]}), tau = {tau * 1000:.1f} ms,"
      f" 99% after {t99 * 1000:.0f} ms and {x99 * 100:.2f} cm,"
      f" Re = {rho_a * v1 * d / mu:.2f}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("4.4.4", size=(6.4, 4.4))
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
