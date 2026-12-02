# The Riccati equation y' = x^2 + y^2, y(0) = 0 of Section 2.1.  The substitution
# y = -u'/u gives the LINEAR equation u'' + x^2 u = 0, u(0) = 1, u'(0) = 0.
# The solution y blows up exactly where u first vanishes, so we find that zero.
import numpy as np
from scipy.integrate import solve_ivp

def system(x, z):                     # z = (u, u')
    return [z[1], -x**2 * z[0]]

def u_is_zero(x, z):
    return z[0]
u_is_zero.terminal = True

sol = solve_ivp(system, [0, 3], [1, 0], events=u_is_zero, rtol=1e-12, atol=1e-12,
                dense_output=True)
print(f"first zero of u: x = {sol.t_events[0][0]:.6f}")
for x in (1.0, 1.5, 1.9, 2.0):
    u, du = sol.sol(x)
    print(f"x = {x}:  y = -u'/u = {-du / u:12.6f}")

# the same equation solved directly for y (Section 2.4 gave y(1) = 0.3502318)
f = lambda x, y: [x**2 + y[0]**2]
direct = solve_ivp(f, [0, 2.0], [0], rtol=1e-12, atol=1e-12, dense_output=True)
for x in (1.0, 1.5, 1.9, 2.0):
    print(f"x = {x}:  y directly = {direct.sol(x)[0]:12.6f}")
