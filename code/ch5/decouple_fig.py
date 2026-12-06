# Figure 5.5.1 -- the decoupled system x' = -x, y' = -2y (Example 5.5.1):
# the field of directions and the orbits, the parabolas y = C x^2.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)
g = np.linspace(-0.9, 0.9, 9)
X, Y = np.meshgrid(g, g)
ang = np.radians(np.arange(0, 360, 30) + 15)
starts = np.c_[np.cos(ang), np.sin(ang)]
tt = np.linspace(0, 6, 601)
name = "a"
f = lambda t, u: [-u[0], -2 * u[1]]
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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("5.5.1", 1, 1, size=(4.4, 4.4))
field(a, DATA / "decouple_field_a.csv")
o = read(DATA / "decouple_orbits_a.csv")
for j in range(len(starts)):
    a.plot(o[f"x{j}"], o[f"y{j}"], color=TANK, lw=1.2)
a.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), aspect="equal",
      xlabel="$x$", ylabel="$y$")
middle(a)
show(fig)
