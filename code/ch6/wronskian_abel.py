# Example 6.1.4: two solutions of t^2 y'' - 3t y' + 4y = 0 on t > 0, their
# Wronskian computed directly and by Abel's formula, and an initial value problem.
import sympy as sp

t = sp.symbols("t", positive=True)
L = lambda y: t**2 * y.diff(t, 2) - 3 * t * y.diff(t) + 4 * y
y1, y2 = t**2, t**2 * sp.log(t)
print("L[y1] =", sp.simplify(L(y1)), "   L[y2] =", sp.simplify(L(y2)))
W = sp.simplify(sp.wronskian([y1, y2], t))
print("Wronskian:", W)
abel = W.subs(t, 1) * sp.exp(-sp.integrate(-3 / t, (t, 1, t)))   # p = -3/t
print("Abel's formula from t = 1:", sp.simplify(abel))
c1, c2 = sp.symbols("c1 c2")
y = c1 * y1 + c2 * y2
cs = sp.solve([y.subs(t, 1) - 2, y.diff(t).subs(t, 1) - 1], [c1, c2])
print("y(1) = 2, y'(1) = 1:", cs, "  y =", y.subs(cs))
