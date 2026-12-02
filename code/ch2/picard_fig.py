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

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["picard_iterates.csv"])
