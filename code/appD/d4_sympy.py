import sympy as sp
t = sp.symbols("t")
T = sp.Function("T")
ode = sp.Eq(T(t).diff(t), -sp.Rational(9, 100) * (T(t) - 24))
print(sp.dsolve(ode, T(t), ics={T(0): 88}))  # Eq(T(t), 24 + 64*exp(-9*t/100))
print(sp.classify_ode(ode, T(t))[:3])        # ('separable', '1st_exact', ...)
