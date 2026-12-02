import sympy as sp

def is_linear(eq, f):
    """Linear = no products, powers or functions of f and its derivatives,
    i.e. every second partial derivative with respect to them is zero."""
    v = f.args[0]                          # independent variable
    n = sp.ode_order(eq, f)
    z = sp.symbols(f"z0:{n + 1}")          # z0 = f, z1 = f', z2 = f'', ...
    expr = eq.lhs - eq.rhs
    for i in range(n, -1, -1):             # highest derivative first
        expr = expr.subs(f.diff(v, i), z[i])
    return all(sp.diff(expr, a, b) == 0 for a in z for b in z)

t = sp.symbols("t")
k, Ta, s, m, c, kk = sp.symbols("k T_a sigma m c kappa", positive=True)
T, x = sp.Function("T"), sp.Function("x")

models = {
    "coffee (Newton)":    (sp.Eq(T(t).diff(t), -k*(T(t) - Ta)), T(t)),
    "coffee + radiation": (sp.Eq(T(t).diff(t),
                           -k*(T(t) - Ta) - s*(T(t)**4 - Ta**4)), T(t)),
    "car suspension":     (sp.Eq(m*x(t).diff(t, 2) + c*x(t).diff(t)
                           + kk*x(t), 0), x(t)),
}
for name, (eq, f) in models.items():
    print(f"{name:20s} order {sp.ode_order(eq, f)}   linear: {is_linear(eq, f)}")
