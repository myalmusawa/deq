# Section 6.5: Cauchy-Euler equations with SymPy (Examples 6.5.1, 6.5.3, 6.5.4),
# then the pipe wall r^2 T'' + r T' = 0, T(r1) = T1, T(r2) = T2 (Example 6.5.5).
import sympy as sp

x = sp.symbols("x", positive=True)
y = sp.Function("y")
for lhs, rhs in [(x**2 * y(x).diff(x, 2) - 2 * x * y(x).diff(x) - 4 * y(x), 0),
                 (x**2 * y(x).diff(x, 2) + x * y(x).diff(x) + 4 * y(x), 0),
                 (x**2 * y(x).diff(x, 2) + x * y(x).diff(x) - y(x), sp.log(x))]:
    print(sp.dsolve(sp.Eq(lhs, rhs)))
r, r1, r2, T1, T2 = sp.symbols("r r1 r2 T1 T2", positive=True)
T = sp.Function("T")
wall = sp.Eq(r**2 * T(r).diff(r, 2) + r * T(r).diff(r), 0)
sol = sp.dsolve(wall, ics={T(r1): T1, T(r2): T2}).rhs
print("T(r) =", sp.simplify(sol))
vals = {r1: sp.Rational(20, 100), r2: sp.Rational(23, 100), T1: 30, T2: 45}
print("mid-wall:", sp.N(sol.subs(vals).subs(r, sp.Rational(215, 1000)), 4))
