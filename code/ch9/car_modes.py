# Section 9.3: the quarter car with its wheel (Example 8.6.3) as a system of
# four first-order equations, x = (x1, x2, v1, v2). Its eigenvalues come in two
# complex pairs: the bounce of the body and the hop of the wheel.
import numpy as np

m1, m2, k, c, kt = 300.0, 30.0, 20000.0, 1500.0, 160000.0
A = np.array([[0, 0, 1, 0],
              [0, 0, 0, 1],
              [-k / m1, k / m1, -c / m1, c / m1],
              [k / m2, -(k + kt) / m2, c / m2, -c / m2]])
lam, P = np.linalg.eig(A)
for l, v in zip(lam, P.T):
    if l.imag > 0:                         # one of each pair is enough
        f, zeta = abs(l) / (2 * np.pi), -l.real / abs(l)
        r = v[1] / v[0]                    # the wheel against the body
        print(f"lambda = {l.real:.2f} + {l.imag:.2f}i: {f:.2f} Hz, "
              f"zeta = {zeta:.2f}; wheel/body {abs(r):.2f}, "
              f"phase {np.degrees(np.angle(r)):.0f} deg")
print("trace", np.trace(A), "= sum of eigenvalues", lam.sum().real.round(6))
