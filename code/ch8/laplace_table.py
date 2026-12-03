# Section 8.1: transforms from the definition with SymPy, and one check by
# numerical integration (the valve open for two minutes, Example 8.1.3).
import numpy as np
import sympy as sp
from scipy.integrate import quad

t, s, b = sp.symbols("t s b", positive=True)
for f in [sp.Integer(1), t**3, sp.exp(-2 * t), sp.cos(b * t),
          sp.exp(-t) * sp.sin(2 * t), t * sp.exp(-3 * t), 1 / sp.sqrt(t)]:
    F = sp.laplace_transform(f, t, s, noconds=True)
    print(f"{str(f):18s} -> {sp.simplify(F)}")
valve = sp.Piecewise((1, t < 2), (0, True))
F = sp.laplace_transform(valve, t, s, noconds=True)
print("valve              ->", sp.simplify(F))
num = quad(lambda u: np.exp(-u) * (u < 2), 0, 50, points=[2])[0]
print(f"at s = 1: numerical {num:.6f}, formula 1 - e^-2 = {1 - np.exp(-2):.6f}")
