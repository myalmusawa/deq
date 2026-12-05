# Section 9.1: three tanks in the plant (illustrative: 1000 m^3 each, F = 5,
# recirculation R = 1 m^3/min from tank 2 to 1 and from 3 to 2). The intake
# jumps from 40 to 42 at t = 0. Solve X' = A X + B numerically and compare
# with the formula built from the three solutions of Example 9.1.3.
import numpy as np
from scipy.integrate import solve_ivp

V, F, R, cin = 1000.0, 5.0, 1.0, 42.0
A = np.array([[-(F + R), R, 0],
              [F + R, -(F + 2 * R), R],
              [0, F + R, -(F + R)]]) / V
B = np.array([F * cin / V, 0, 0])
print("column sums of V*A:", (V * A).sum(axis=0))          # what leaves
sol = solve_ivp(lambda t, X: A @ X + B, (0, 1500), [40, 40, 40],
                t_eval=[200, 600, 1343], rtol=1e-10, atol=1e-12)
Phi0 = np.array([[1, 1, 1], [3, 0, -4], [6, -6, 6]])     # v1, v2, v3
lam = np.array([-3, -6, -10]) / 1000
C = np.linalg.solve(Phi0, [-2, -2, -2])                  # Phi(0) C = -2
print("C =", np.round(C, 5), " det Phi(0) =", round(np.linalg.det(Phi0)))
for k, t in enumerate(sol.t):
    formula = cin + Phi0 @ (C * np.exp(lam * t))
    print(f"t = {t:4.0f}: solve_ivp {np.round(sol.y[:, k], 4)}")
    print(f"          formula   {np.round(formula, 4)}")
