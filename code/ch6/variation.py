# Section 6.4: variation of parameters. The particular solution of y'' + y = sec t
# (Example 6.4.1) by formula (6.4.2), then y'' + y = exp(-t^2) from rest by the
# integral (6.4.3), computed numerically and compared with solve_ivp.
import numpy as np
import sympy as sp
t = sp.symbols("t")
y1, y2, g = sp.cos(t), sp.sin(t), sp.sec(t)
W = sp.simplify(sp.wronskian([y1, y2], t))
u1 = sp.integrate(sp.simplify(-y2 * g / W), t)
u2 = sp.integrate(sp.simplify(y1 * g / W), t)
yp = sp.simplify(u1 * y1 + u2 * y2)
print("W =", W, "   y_p =", yp, "   check:", sp.simplify(yp.diff(t, 2) + yp - g))
from scipy.integrate import quad, solve_ivp
f = lambda s: np.exp(-s**2)
Y = lambda T: quad(lambda s: np.sin(T - s) * f(s), 0, T)[0]    # integral (6.4.3)
ts = [1.0, 2.0, 5.0, 10.0]
sol = solve_ivp(lambda s, u: [u[1], f(s) - u[0]], (0, 10), [0, 0], t_eval=ts,
                rtol=1e-12, atol=1e-12)
for T, ynum in zip(ts, sol.y[0]):
    print(f"t = {T:4.1f}: integral {Y(T):+.10f}   solve_ivp {ynum:+.10f}")
