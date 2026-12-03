# Section 8.2: the car x'' + 2x' + 5x = cos 3t from rest, by the transform:
# X(s) from (8.2.1), partial fractions, the way back, and a check with dsolve.
import sympy as sp

t, s = sp.symbols("t s", positive=True)
F = sp.laplace_transform(sp.cos(3 * t), t, s, noconds=True)
a, b, c, x0, v0 = 1, 2, 5, 0, 0
X = (F + (a * s + b) * x0 + a * v0) / (a * s**2 + b * s + c)     # (8.2.3)
print("X(s) =", sp.factor(X))
print("partial fractions:", sp.apart(X, s))
x = sp.inverse_laplace_transform(X, s, t)
print("x(t) =", sp.simplify(x))
y = sp.Function("y")
ode = sp.Eq(y(t).diff(t, 2) + 2 * y(t).diff(t) + 5 * y(t), sp.cos(3 * t))
d = sp.dsolve(ode, ics={y(0): 0, y(t).diff(t).subs(t, 0): 0}).rhs
print("x - (solution of dsolve) =", sp.simplify(x - d))
