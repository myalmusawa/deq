import sympy as sp
from sympy.solvers.ode.subscheck import checksysodesol

t = sp.symbols("t")
k, Ta, C = sp.symbols("k T_a C")
T, x, v = sp.Function("T"), sp.Function("x"), sp.Function("v")

# 1) coffee: the whole family at once, for every C
newton = sp.Eq(T(t).diff(t), -k*(T(t) - Ta))
print("coffee    :", sp.checkodesol(newton, sp.Eq(T(t), Ta + C*sp.exp(-k*t))))

# 2) car: a correct function, then a wrong one
car = sp.Eq(x(t).diff(t, 2) + 2*x(t).diff(t) + 5*x(t), 0)
print("car right :", sp.checkodesol(car, sp.Eq(x(t), sp.exp(-t)*sp.cos(2*t))))
print("car wrong :", sp.checkodesol(car, sp.Eq(x(t), sp.exp(-t)*sp.cos(t))))

# 3) a system: position and velocity together
system = [sp.Eq(x(t).diff(t), v(t)), sp.Eq(v(t).diff(t), -x(t))]
print("system    :", checksysodesol(system,
      [sp.Eq(x(t), sp.cos(t)), sp.Eq(v(t), -sp.sin(t))]))
