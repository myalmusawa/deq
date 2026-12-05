# Section 9.8: three coastal compartments around the outfall of Shuqaiq 3.
# Sourced (data/ch9/brine_sources.csv): 450,000 m^3/day of water from an
# intake of 1,000,000 m^3/day, ambient 40 g/L, the 10 % coral limit. Assumed:
# half rings of radius 0.5, 2 and 6 km, 10 m deep, exchange speed ue (m/s).
import numpy as np
from pathlib import Path
from scipy.linalg import expm

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
rows = [l.strip().split(",") for l in open(DATA / "brine_sources.csv")
        if not l.startswith("#")][1:]
val = {name: float(x) for name, x, unit in rows}
Qp, Qin, Sa = val["product"] / 1e6, val["intake"] / 1e6, val["ambient"]
Qb, W = Qin - Qp, Qp * Sa          # brine (Mm^3/day), excess salt (kt/day)
print(f"brine {Qb:.2f} Mm^3/day at {Sa * Qin / Qb:.1f} g/L, load {W:.0f} kt/day")
h, r = 10.0, np.array([500.0, 2000.0, 6000.0])
V = np.pi * np.diff(np.r_[0, r] ** 2) / 2 * h / 1e6     # million m^3


def model(ue, W=W):
    E12, E23, E3 = np.pi * r * h * ue * 86400 / 1e6    # Mm^3/day
    M = np.array([[-(Qb + E12), E12, 0],
                  [Qb + E12, -(Qb + E12 + E23), E23],
                  [0, Qb + E23, -(Qb + E23 + E3)]])
    return M / V[:, None], np.array([W / V[0], 0, 0])


A, f = model(0.02)
us = np.linalg.solve(A, -f)                              # steady state
print("steady excess (g/L):", np.round(us, 3), " stored:", round(V @ us), "kt")
lam = np.linalg.eigvals(A).real
print("time constants (h):", np.round(np.sort(-24 / lam), 1))
t = np.arange(0, 6.001, 0.01)
down = np.array([expm(A * s) @ us for s in t])           # after a shutdown
k = np.argmax(down[:, 0] < 0.1 * us[0])
print(f"after a shutdown the near zone is below 10 % in {24 * t[k]:.0f} h")
for ue in (0.002, 0.005, 0.01, 0.05):
    print(f"ue = {ue}: near zone {np.linalg.solve(*model(ue))[0] * -1:.2f} g/L")
print("coral limit:", val["threshold"] * Sa, "g/L above ambient")
