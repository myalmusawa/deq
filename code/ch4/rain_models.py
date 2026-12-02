# Two drag laws against the terminal speeds measured by Gunn and Kinzer (1949)
from pathlib import Path
import numpy as np
import pandas as pd

g, rho_w, rho_a, mu = 9.81, 998.0, 1.204, 1.81e-5   # SI units, air at 20 C
DATA = Path(__file__).resolve().parents[2] / "data"   # the book's data folder
m = pd.read_csv(DATA / "ch4/gunn_kinzer_1949.csv", comment="#")
d = m.diameter_mm.to_numpy() / 1000                 # diameter, m
v = m.speed_cm_s.to_numpy() / 100                   # measured speed, m/s
stokes = rho_w * g * d**2 / (18 * mu)               # linear drag: nothing fitted
Cd = 4 * rho_w * g * 0.002 / (3 * rho_a * 6.49**2)  # fitted to the 2 mm drop
quad = np.sqrt(4 * rho_w * g * d / (3 * Cd * rho_a))  # quadratic drag
Re = rho_a * v * d / mu                             # Reynolds number
print(f"Cd = {Cd:.2f}\n  d mm   measured   Stokes  quadratic       Re")
for i in [0, 1, 2, 5, 10, 15, 25, 34]:
    print(f"{1000 * d[i]:5.3f} {v[i]:9.2f} {stokes[i]:9.2f} {quad[i]:9.2f}"
          f" {Re[i]:9.1f}")
