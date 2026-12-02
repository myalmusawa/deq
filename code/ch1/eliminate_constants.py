import sympy as sp

x, c, c1, c2 = sp.symbols("x c c1 c2")
y = sp.Function("y")(x)

# circles x^2 + y^2 = 2 c x: one constant, one derivative
F = x**2 + y**2 - 2 * c * x
c_of_xy = sp.solve(F, c)[0]                      # c from the relation itself
dF = sp.diff(F, x).subs(c, c_of_xy)              # differentiate, then remove c
print("y' =", sp.cancel(sp.solve(dF, y.diff(x))[0]))

# y = c1 e^x + c2 e^(-x): two constants, two derivatives
Y = c1 * sp.exp(x) + c2 * sp.exp(-x)
cs = sp.solve([y - Y, y.diff(x) - Y.diff(x)], [c1, c2])
print("y'' =", sp.simplify(Y.diff(x, 2).subs(cs)))
