# Figure 2.5.2 -- the first four Picard iterates for y' = x^2 + y^2, y(0) = 0,
# and the solution itself (computed accurately with solve_ivp).
import numpy as np
import sympy as sp
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
x, s = sp.symbols("x s")
xs = np.linspace(0, 1.85, 200)
cols, phi = [xs], sp.Integer(0)
for n in range(1, 5):
    phi = sp.expand(sp.integrate(s**2 + phi.subs(x, s) ** 2, (s, 0, x)))
    cols.append(sp.lambdify(x, phi, "numpy")(xs))
sol = solve_ivp(lambda t, y: [t**2 + y[0] ** 2], [0, 1.85], [0.0], rtol=1e-12, atol=1e-12,
                dense_output=True)
cols.append(sol.sol(xs)[0])
np.savetxt(DATA / "picard_iterates.csv", np.c_[tuple(cols)], delimiter=",",
           header="x,p1,p2,p3,p4,y", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.5.2", size=(6.4, 4))
d = read(DATA / "picard_iterates.csv")
ax.plot(d["x"], d["y"], color=COFFEE, lw=2.8)
for k, (alpha, y) in enumerate(((0.35, 2.05), (0.55, 3.2), (0.75, 4.45), (1.0, 5.6)), start=1):
    ax.plot(d["x"], d[f"p{k}"], color=TEAL, alpha=alpha, lw=1.6)
    ax.text(1.96, y, f"$\\phi_{k}$", color=TEAL, alpha=max(alpha, 0.6), fontsize=9, va="center")
ax.text(1.74, 6.4, "$y(x)$", color=COFFEE, ha="right", va="center")
ax.set(xlim=(0, 1.95), ylim=(0, 7), xticks=[0, 0.5, 1, 1.5], yticks=[0, 2, 4, 6], xlabel="$x$", ylabel="$y$")
left(ax)
show(fig)
