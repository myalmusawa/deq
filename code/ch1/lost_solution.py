import sympy as sp

x = sp.symbols("x")
y = sp.Function("y")
eq = sp.Eq(y(x).diff(x), -y(x)**2)

print("dsolve :", sp.dsolve(eq))                         # the family SymPy finds
print("y = 0  :", sp.checkodesol(eq, sp.Eq(y(x), 0)))    # is y = 0 a solution?
