# Section 10.1: equilibria and linearization of the predator-prey model
# with a limited prey (illustrative values, tonnes and years), then a check
# of what the linearization predicts against the computed solution, and the
# periods of the model without K near and far from its centre.
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

x, y = sp.symbols("x y")
R = sp.Rational
a, b, c, d, K = 1, R(1, 500), R(1, 2), R(1, 2000), 3000
F = sp.Matrix([a*x*(1 - x/K) - b*x*y, -c*y + d*x*y])
J = F.jacobian([x, y])                 # the matrix of partial derivatives
print("J =", J)
for p in sp.solve(F, [x, y], dict=True):
    Jp = J.subs(p)
    lam = [complex(v) for v in Jp.eigenvals()]
    print((p[x], p[y]), " tr =", Jp.trace(), " det =", Jp.det(),
          " eigenvalues", np.round(lam, 4))
lam = complex(list(J.subs({x: 1000, y: R(1000, 3)}).eigenvals())[0])
print("predicted: period", round(2*np.pi/abs(lam.imag), 3),
      "years, factor per cycle", round(np.exp(2*np.pi*lam.real/abs(lam.imag)), 4))

f = sp.lambdify((x, y), F)
sol = solve_ivp(lambda t, z: f(*z).ravel(), (0, 70), [800, 300], rtol=1e-10,
                atol=1e-10, dense_output=True)
t = np.linspace(0, 70, 70001)
u = sol.sol(t)[0] - 1000               # the prey, measured from x* = 1000
top = np.where((u[1:-1] > u[:-2]) & (u[1:-1] > u[2:]))[0] + 1
print("maxima of x - x* at t =", np.round(t[top], 2))
print("time between maxima:", np.round(np.diff(t[top]), 3))
print("ratio of maxima:    ", np.round(u[top][1:] / u[top][:-1], 4))

g = lambda t, z: [z[0] - z[0]*z[1]/500, -z[1]/2 + z[0]*z[1]/2000]   # K = infinity
for z0 in [(1010, 500), (1100, 500), (500, 500), (800, 300)]:
    s = solve_ivp(g, (0, 40), z0, rtol=1e-11, atol=1e-11, dense_output=True)
    w = s.sol(t[:40001])[0]
    top = np.where((w[1:-1] > w[:-2]) & (w[1:-1] > w[2:]))[0] + 1
    print("no K, from", z0, ": period", round(np.diff(t[top]).mean(), 3))
