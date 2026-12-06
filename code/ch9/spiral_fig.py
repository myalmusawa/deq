# Figure 9.3.2 -- an unstable spiral point: X' = X - Y, Y' = X + Y, whose
# trajectories are the logarithmic spirals rho = C e^theta of Example 3.4.6
# (Example 9.3.3). Each turn multiplies the distance by e^(2 pi).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
A = np.array([[1.0, -1.0], [1.0, 1.0]])
g = np.linspace(-1, 1, 11)[1:-1]
X, Y = np.meshgrid(g, g)
u, w = X - Y, X + Y
n = np.hypot(u, w)
n[n == 0] = 1
du, dw = 0.13 * u / n, 0.13 * w / n
np.savetxt(DATA / "spiral_field.csv", np.c_[(X - du / 2).ravel(),
           (Y - dw / 2).ravel(), du.ravel(), dw.ravel()], delimiter=",",
           header="x,y,u,v", comments="", fmt="%.6f")
tt = np.linspace(0, 6, 1201)
cols = []
for a0 in np.radians([0, 120, 240]):
    s = solve_ivp(lambda t, z: A @ z, (0, 6), (0.004 * np.cos(a0),
                  0.004 * np.sin(a0)), t_eval=tt, rtol=1e-10, atol=1e-12)
    ok = (np.abs(s.y[0]) <= 1) & (np.abs(s.y[1]) <= 1)
    cols += [np.where(ok, s.y[0], np.nan), np.where(ok, s.y[1], np.nan)]
np.savetxt(DATA / "spiral_orbits.csv", np.column_stack(cols), delimiter=",",
           header=",".join(f"x{k},y{k}" for k in range(3)), comments="",
           fmt="%.6f")
print("one turn multiplies the distance by e^(2 pi) =",
      round(np.exp(2 * np.pi), 1))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("9.3.2", 1, 1, size=(4.2, 4.2))
o = read(DATA / "spiral_orbits.csv")
for k, col in zip(range(3), (TANK, TEAL, ORANGE)):
    a.plot(o[f"x{k}"], o[f"y{k}"], color=col, lw=1)
a.set(xlim=(-1, 1), ylim=(-1, 1), aspect="equal", xlabel="X", ylabel="Y")
show(fig)
