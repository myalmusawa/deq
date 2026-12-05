# Section 9.7: the matrix exponential by SciPy, for the three tanks of
# Example 9.1.3. e^{At} gives the solution at once; stepping with e^{Ah} is
# exact for any step h, while Euler's method needs h < 2/0.010 = 200 min.
import numpy as np
from scipy.linalg import expm

A = np.array([[-6, 1, 0], [6, -7, 1], [0, 6, -6]]) / 1000
u0 = np.array([-2.0, -2.0, -2.0])              # c(0) - 42
print("c(600) by expm:", np.round(42 + expm(600 * A) @ u0, 4))
P = np.array([[1, 1, 1], [3, 0, -4], [6, -6, 6]])
D = np.diag(np.exp(600 * np.array([-3, -6, -10]) / 1000))
gap = np.abs(P @ D @ np.linalg.inv(P) - expm(600 * A)).max()
print("largest difference from P e^{Dt} P^-1:", gap)
for h in (150, 250):
    E, u, v = expm(h * A), u0.copy(), u0.copy()
    for k in range(3000 // h):
        u = E @ u                                # an exact step
        v = v + h * (A @ v)                      # an Euler step
    print(f"h = {h}: tank 3 at t = {3000 // h * h}: expm {42 + u[2]:.4f},"
          f" Euler {42 + v[2]:.4f}")
G = expm(100 * A)[:, 0]                        # a pulse into tank 1
print("100 min after a unit pulse into tank 1:", np.round(G, 3))
