# The coffee cup with SciPy's solve_ivp, the tool behind most numbers in this book
import numpy as np
from scipy.integrate import solve_ivp

def f(t, T):                    # right-hand side of T' = f(t, T): t comes first
    return -0.09 * (T - 24)

sol = solve_ivp(f, [0, 30], [88], rtol=1e-6, atol=1e-6, dense_output=True)
print(sol.message)                             # did it reach t = 30?
T7 = sol.sol(7)[0]                             # the solution between the steps
print(f"T(7) = {T7:.5f}, error {T7 - (24 + 64 * np.exp(-0.63)):.1e}")
print(f"{len(sol.t) - 1} steps, f computed {sol.nfev} times")
print("step lengths:", np.round(np.diff(sol.t), 2))
