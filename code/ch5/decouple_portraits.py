# Figure 5.5.1 -- (a) the decoupled system x' = -x, y' = -2y; (b) the two rooms
# x' = -2x + y, y' = x - 2y (Example 5.5.4, illustrative rates per hour), whose
# sum s = x + y and difference d = x - y obey s' = -s and d' = -3d.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)
systems = {"a": lambda t, u: [-u[0], -2 * u[1]],
           "b": lambda t, u: [-2 * u[0] + u[1], u[0] - 2 * u[1]]}

g = np.linspace(-0.9, 0.9, 9)
X, Y = np.meshgrid(g, g)
ang = np.radians(np.arange(0, 360, 30) + 15)
starts = np.c_[np.cos(ang), np.sin(ang)]
tt = np.linspace(0, 6, 601)
for name, f in systems.items():
    u, w = f(0, [X, Y])
    n = np.hypot(u, w)
    n[n == 0] = 1
    du, dw = 0.09 * u / n, 0.09 * w / n          # arrows 0.09 units long
    np.savetxt(DATA / f"decouple_field_{name}.csv",
               np.c_[(X - du / 2).ravel(), (Y - dw / 2).ravel(), du.ravel(), dw.ravel()],
               delimiter=",", header="x,y,u,v", comments="", fmt="%.5f")
    orb = []
    for x0, y0 in starts:
        s = solve_ivp(f, (0, 6), [x0, y0], t_eval=tt, rtol=1e-10, atol=1e-12)
        orb += [s.y[0], s.y[1]]
    np.savetxt(DATA / f"decouple_orbits_{name}.csv", np.column_stack(orb), delimiter=",",
               header=",".join(f"x{j},y{j}" for j in range(len(starts))), comments="",
               fmt="%.5f")

# check the formulas of Example 5.5.4 from (x, y) = (1, 0)
s = solve_ivp(systems["b"], (0, 6), [1, 0], t_eval=tt, rtol=1e-10, atol=1e-12)
x = 0.5 * np.exp(-tt) + 0.5 * np.exp(-3 * tt)
y = 0.5 * np.exp(-tt) - 0.5 * np.exp(-3 * tt)
print(f"two rooms from (1, 0): largest difference from the formulas "
      f"{max(abs(s.y[0] - x).max(), abs(s.y[1] - y).max()):.1e}")
k = np.argmax(y)
print(f"room 2 is highest at t = ln(3)/2 = {np.log(3) / 2:.3f} h: y = {y[k]:.3f}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.5.1", 1, 2, size=(9, 4.2))
for a, name in zip(ax, systems):
    field(a, DATA / f"decouple_field_{name}.csv")
    o = read(DATA / f"decouple_orbits_{name}.csv")
    for j in range(len(starts)):
        a.plot(o[f"x{j}"], o[f"y{j}"], color=TANK, lw=1.2)
    a.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), aspect="equal", xlabel="$x$", ylabel="$y$")
    middle(a)
ax[1].plot([-1, 1], [-1, 1], "--", color=ORANGE, lw=1)
ax[1].plot([-1, 1], [1, -1], "--", color=ORANGE, lw=1)
show(fig)
