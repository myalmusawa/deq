# Section 6.2: roots of characteristic equations, exact (SymPy, with their
# multiplicities) and in floating point (NumPy), then a general solution.
import numpy as np
import sympy as sp

r, t = sp.symbols("r t")
cases = {"y'' + y' - 6y": [1, 1, -6],          # Example 6.2.1
         "y'' + 4y' + 4y": [1, 4, 4],          # Example 6.2.2
         "y'' + 2y' + 5y": [1, 2, 5],          # Example 6.2.3
         "y'''' + 2y'' + y": [1, 0, 2, 0, 1],  # Example 6.2.5
         "y''' - 3y'' + 3y' - y": [1, -3, 3, -1]}
for name, coeffs in cases.items():
    exact = sp.roots(sp.Poly(coeffs, r))       # {root: multiplicity}
    print(f"{name}:  SymPy {exact}")
    print("    NumPy", np.round(np.roots(coeffs), 10))
y = sp.Function("y")
print(sp.dsolve(y(t).diff(t, 4) + 2 * y(t).diff(t, 2) + y(t)))
