# Section 8.3: a valve injects R kg/min into the tank (V/F = 200 min) for two
# minutes from t = 300. The exact answer comes from the step; a numerical
# solver can step right over a pulse it has never seen.
import numpy as np
from scipy.integrate import solve_ivp

R, a, d = 5.0, 300.0, 2.0                       # illustrative values
r = lambda t: R * (a <= t < a + d)              # R [U(t-a) - U(t-a-d)]
rhs = lambda t, m: [r(t) - m[0] / 200]
g = lambda u: 200 * R * (1 - np.exp(-u / 200)) * (u >= 0)
exact = lambda t: g(t - a) - g(t - a - d)       # from the transform
print(f"exact: peak {exact(a + d):.3f} kg at t = {a + d:.0f}")
s = solve_ivp(rhs, (0, 1000), [0.0])
print(f"default steps: {len(s.t)} steps, largest m {s.y[0].max():.3f}")
print("  the step sizes:", np.round(np.diff(s.t)[-3:], 1))
s = solve_ivp(rhs, (0, 1000), [0.0], max_step=1.0)
print(f"max_step = 1: {len(s.t)} steps, largest m {s.y[0].max():.3f}")
m, top = [0.0], 0.0
for t0, t1 in [(0, a), (a, a + d), (a + d, 1000)]:    # stop at each switch
    s = solve_ivp(rhs, (t0, t1), m, rtol=1e-8, atol=1e-10)
    m, top = [s.y[0][-1]], max(top, s.y[0].max())
print(f"split at the switches: largest m {top:.3f}, at t = 1000 {m[0]:.3f}"
      f" (exact {exact(1000.0):.3f})")
