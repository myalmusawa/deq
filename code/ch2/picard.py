# Picard iteration for y' = x^2 + y^2, y(0) = 0:
#   phi_{n+1}(x) = integral from 0 to x of (s^2 + phi_n(s)^2) ds,  phi_0 = 0.
# We compare phi_n(1) and phi_n(1.5) with accurate RK4 values (Section 2.4).
import sympy as sp

x, s = sp.symbols("x s")
y1, y15 = 0.3502318443, 1.5174475439          # accurate values of y(1) and y(1.5)

phi = sp.Integer(0)
for n in range(1, 7):
    phi = sp.expand(sp.integrate(s**2 + phi.subs(x, s)**2, (s, 0, x)))
    e1 = y1 - float(phi.subs(x, 1))
    e15 = y15 - float(phi.subs(x, sp.Rational(3, 2)))
    print(f"n = {n}: degree {int(sp.degree(phi, x)):3d}   error at 1: {e1:.1e}"
          f"   error at 1.5: {e15:.1e}")
    if n == 3:
        print("        phi_3 =", phi)
