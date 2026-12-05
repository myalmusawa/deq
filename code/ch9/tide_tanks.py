# Section 9.6: the intake salinity follows the tide, 40 + 0.5 sin(w t), with
# the period 12.42 h of Problem 4.1 (the amplitude 0.5 is illustrative), into
# the three tanks of Example 9.1.3 (R = 1). The lasting part of the answer is
# Im(V e^{i w t}) with (i w I - A) V = f0 (Theorem 9.6.1).
import numpy as np
from scipy.integrate import solve_ivp

V, F, R = 1000.0, 5.0, 1.0
A = np.array([[-(F + R), R, 0], [F + R, -(F + 2 * R), R],
              [0, F + R, -(F + R)]]) / V
w = 2 * np.pi / (12.42 * 60)
f0 = np.array([F * 0.5 / V, 0, 0])            # the tidal part of b
Vc = np.linalg.solve(1j * w * np.eye(3) - A, f0)
print("amplitudes:", np.round(abs(Vc), 4))
print("lags (min):", np.round(-np.angle(Vc) / w))
rhs = lambda t, u: A @ u + f0 * np.sin(w * t)  # u = c - 40
s = solve_ivp(rhs, (0, 6000), [0, 0, 0], max_step=10, dense_output=True)
t = np.linspace(4500, 6000, 3001)             # long after the start
print("solve_ivp, half the swing:", np.round(np.ptp(s.sol(t), axis=1) / 2, 4))
