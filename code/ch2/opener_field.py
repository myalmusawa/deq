# Chapter 2 opener -- illustrative fish stock with constant harvest,
# P' = 0.5 P (1 - P/1000) - 100: direction field, a few solutions and one Euler polygon.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
f = lambda t, P: 0.5 * P * (1 - P / 1000) - 100

# axes: t in [0, 14] drawn 10 cm wide, P in [0, 1100] drawn 5.6 cm high
px, py, L = 10 / 14, 5.6 / 1100, 0.3
tt, PP = np.meshgrid(np.arange(0.5, 14, 0.9), np.arange(40, 1100, 70))
s = f(tt, PP)
n = np.hypot(px, py * s)
du, dv = L / n, L * s / n
np.savetxt(DATA / "opener_field.csv", np.c_[(tt - du / 2).ravel(), (PP - dv / 2).ravel(),
           du.ravel(), dv.ravel()], delimiter=",", header="t,P,u,v", comments="", fmt="%.4f")

zero = lambda t, P: P[0]
zero.terminal = True
for P0 in (1080, 900, 560, 330, 285, 268, 200, 110):
    s = solve_ivp(lambda t, P: [f(t, P[0])], [0, 14], [P0], events=zero,
                  rtol=1e-9, dense_output=True)
    t = np.linspace(0, s.t[-1], 200)
    np.savetxt(DATA / f"opener_P{P0}.csv", np.c_[t, s.sol(t)[0]], delimiter=",",
               header="t,P", comments="", fmt="%.4f")

h, t, P = 3.0, [0.0], [420.0]                  # Euler polygon from P(0) = 420
while t[-1] < 13.9:
    P.append(P[-1] + h * f(t[-1], P[-1]))
    t.append(t[-1] + h)
np.savetxt(DATA / "opener_euler.csv", np.c_[t, P], delimiter=",", header="t,P",
           comments="", fmt="%.4f")
s = solve_ivp(lambda t, P: [f(t, P[0])], [0, 14], [420.0], rtol=1e-9, dense_output=True)
t = np.linspace(0, 14, 200)
np.savetxt(DATA / "opener_P420.csv", np.c_[t, s.sol(t)[0]], delimiter=",",
           header="t,P", comments="", fmt="%.4f")
