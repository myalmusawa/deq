import sympy as sp

t = sp.symbols("t")
T = sp.Function("T")
k = sp.Rational(9, 100)                 # exact 0.09, so SymPy keeps exact numbers

eq = sp.Eq(T(t).diff(t), -k * (T(t) - 24))
sol = sp.dsolve(eq, ics={T(0): 88})     # the equation together with T(0) = 88

print(sol)
print("T(10) =", sol.rhs.subs(t, 10).evalf(5))
