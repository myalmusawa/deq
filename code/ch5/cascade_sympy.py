# Two tanks in series (Example 5.1.3) with residence times tau1 = V1/F and
# tau2 = V2/F, solved by SymPy; then what happens when tau1 = tau2.
import sympy as sp

t = sp.symbols("t", nonnegative=True)
T1, T2 = sp.symbols("tau1 tau2", positive=True)
c1, c2 = sp.symbols("c1 c2", cls=sp.Function)

def tanks(a, b):                         # the system with tau1 = a, tau2 = b
    return [sp.Eq(c1(t).diff(t), (42 - c1(t)) / a),
            sp.Eq(c2(t).diff(t), (c1(t) - c2(t)) / b)]

sol = sp.dsolve(tanks(T1, T2), ics={c1(0): 40, c2(0): 40})
C1, C2 = [sp.simplify(s.rhs) for s in sol]
print("c1 =", C1)
print("c2 - 42 =", sp.simplify(C2 - 42))
print("tau1 = 200, tau2 = 100:  c2 =", sp.expand(C2.subs({T1: 200, T2: 100})))
print("tau2 = tau1 in the formula:", C2.subs(T2, T1))
lim = sp.limit(C2.subs(T1, 200), T2, 200)
print("limit as tau2 -> 200:  c2 =", sp.expand(lim))
same = sp.dsolve(tanks(200, 200), ics={c1(0): 40, c2(0): 40})
print("solved with tau1 = tau2 = 200:  c2 =", sp.expand(same[1].rhs))
