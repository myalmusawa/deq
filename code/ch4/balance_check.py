# Two checks on plan B of Example 4.1.1: does the formula solve its equation,
# and does the equation keep the salt books balanced?
import sympy as sp

t = sp.symbols("t", nonnegative=True)
Q = sp.Function("Q")
V = 200 + 5 * t                     # m^3: the tank fills, the outlet is closed
fill = {"right": sp.Eq(Q(t).diff(t), 200),                  # nothing leaves
        "wrong": sp.Eq(Q(t).diff(t), 200 - 5 * Q(t) / V)}  # as in 1.4
for name, ode in fill.items():
    q1 = sp.dsolve(ode, Q(t), ics={Q(0): 0}).rhs              # 0 <= t <= 160
    ok = sp.simplify(q1.diff(t) - ode.rhs.subs(Q(t), q1)) == 0
    q2 = 40000 - (40000 - q1.subs(t, 160)) * sp.exp(-(t - 160) / 200)
    salt_in = 200 * 600                                       # kg up to t = 600
    salt_out = sp.integrate(5 * q2 / 1000, (t, 160, 600))     # leaves after 160
    books = salt_in - salt_out - q2.subs(t, 600)
    print(f"{name}: Q(160) = {float(q1.subs(t, 160)):7.1f} kg,  solves its"
          f" equation: {ok},  in - out - left = {float(books):7.1f} kg")
