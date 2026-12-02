# y' - 2 x y = 1, y(0) = y0.  The integrating factor e^(-x^2) gives
#   y = e^(x^2) (y0 + (sqrt(pi)/2) erf(x)),
# a formula with the error function erf, which SciPy evaluates like any other.
# One starting value separates the solutions that go up from those that go down.
import numpy as np
from scipy.special import erf
from scipy.integrate import solve_ivp

c = np.sqrt(np.pi) / 2
def formula(x, y0):
    return np.exp(x**2) * (y0 + c * erf(x))

f = lambda x, y: [1 + 2 * x * y[0]]
for y0 in (-0.88, -c, -0.89):
    num = solve_ivp(f, [0, 3], [y0], rtol=1e-12, atol=1e-12, dense_output=True)
    print(f"y0 = {y0:.7f}")
    for x in (1, 2, 3):
        print(f"   x = {x}: formula {formula(x, y0):10.5f}"
              f"   numerical {num.sol(x)[0]:10.5f}")

# find the separating value by bisection, using only the numerical solver
X = 4                                    # where we look at the sign of y
lo, hi = -0.89, -0.88                    # y(X) < 0 for lo and y(X) > 0 for hi
for _ in range(30):
    mid = (lo + hi) / 2
    end = solve_ivp(f, [0, X], [mid], rtol=1e-12, atol=1e-12).y[0, -1]
    lo, hi = (mid, hi) if end < 0 else (lo, mid)
rows = [(f"bisection, y({X}) = 0", (lo + hi) / 2),
        (f"formula, -c erf({X})", -c * erf(X)),
        ("separating value, -c", -c)]
for name, val in rows:
    print(f"{name:24s}{val:.9f}")
