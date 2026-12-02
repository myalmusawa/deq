# Chapter 3 opener -- the logistic field P' = 0.5 P (1 - P/1000) and solutions drawn from the
# formula P = K / (1 + A e^(-r t)), A = (K - P0)/P0, that Section 3.1 derives.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch3"
DATA.mkdir(parents=True, exist_ok=True)
r, K = 0.5, 1000
f = lambda P: r * P * (1 - P / K)

# axes: t in [0, 14] drawn 10 cm wide, P in [0, 1600] drawn 5.6 cm high
px, py, L = 10 / 14, 5.6 / 1600, 0.26
tt, PP = np.meshgrid(np.arange(0.5, 14, 0.75), np.arange(60, 1600, 110))
sl = f(PP)
n = np.hypot(px, py * sl)
du, dv = L / n, L * sl / n              # every segment is L cm long on paper
np.savetxt(DATA / "opener_field.csv", np.c_[(tt - du / 2).ravel(), (PP - dv / 2).ravel(),
           du.ravel(), dv.ravel()], delimiter=",", header="t,P,u,v", comments="", fmt="%.5f")

t = np.linspace(0, 14, 281)
for P0 in (20, 80, 250, 1300, 1600):
    A = (K - P0) / P0
    np.savetxt(DATA / f"opener_P{P0}.csv", np.c_[t, K / (1 + A * np.exp(-r * t))],
               delimiter=",", header="t,P", comments="", fmt="%.5f")
print("segments:", du.size, " P(14) from 20:", round(K / (1 + 49 * np.exp(-r * 14)), 1))
