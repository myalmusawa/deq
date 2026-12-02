# Exact equations M dx + N dy = 0: test M_y = N_x, then build the potential F with
#   F(x, y) = int_{x0}^{x} M(s, y0) ds + int_{y0}^{y} N(x, t) dt  (Theorem 3.3.1),
# and check F_x = M and F_y = N.  Finally draw level curves of one potential.
from pathlib import Path
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

x, y, s, t = sp.symbols("x y s t")

def potential(M, N, x0=0, y0=0):
    if sp.simplify(sp.diff(M, y) - sp.diff(N, x)) != 0:
        return None                                   # the test fails: not exact
    F = (sp.integrate(M.subs({x: s, y: y0}), (s, x0, x))
         + sp.integrate(N.subs(y, t), (t, y0, y)))
    assert sp.simplify(sp.diff(F, x) - M) == 0
    assert sp.simplify(sp.diff(F, y) - N) == 0
    return sp.simplify(F)

cases = [("ellipses", 2*x + y, x + 2*y, 0),
         ("example 3.3.1", y*sp.exp(x*y) + 2*x, x*sp.exp(x*y) - 2*y, 0),
         ("car without damper (y = v)", 5*x, y, 0),
         ("car with damper", 5*x + 2*y, y, 0),
         ("orthogonal circles", 2*x*y, y**2 - x**2, 1),
         ("... times 1/y^2", 2*x/y, 1 - x**2/y**2, 1)]
for name, M, N, y0 in cases:
    print(f"{name:28s} F =", potential(M, N, 0, y0))

# level curves of the potential in example 3.3.1; the thick one goes through (0,1)
F = sp.lambdify((x, y), potential(cases[1][1], cases[1][2]), "numpy")
X, Y = np.meshgrid(np.linspace(-2, 2, 401), np.linspace(-1.5, 3.5, 501))
fig, ax = plt.subplots(figsize=(2.9, 3.0))
ax.contour(X, Y, F(X, Y), levels=np.arange(-3, 5.5, 0.5), colors="0.6",
           linewidths=0.6, negative_linestyles="solid")
ax.contour(X, Y, F(X, Y), levels=[F(0, 1)], colors="#1F6F78", linewidths=1.6,
           negative_linestyles="solid")
ax.plot([0], [1], "o", color="#D9531E", ms=4)
ax.plot([0.7131], [2.9757], "o", mfc="w", mec="#1F6F78", ms=4)  # vertical tangent
ax.set_xlabel("$x$"); ax.set_ylabel("$y$", rotation=0)
out = Path(__file__).resolve().parents[1] / "out" / "ch3"   # code/out/ch3
fig.savefig(out / "exact_levels.pdf", bbox_inches="tight")
