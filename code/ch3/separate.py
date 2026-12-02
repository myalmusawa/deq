# Separation of variables, step by step, for y' = g(x) h(y):
#   1. the zeros of h give constant solutions;  2. integrate dy/h(y) and g(x) dx;
#   3. try to solve H(y) = G(x) + C for y;  4. check every answer by substitution.
import sympy as sp

x, C, u = sp.symbols("x C u")

def separate(g, h):
    print("  constant solutions: y =", sp.solve(h, u))
    H = sp.integrate(1 / h, u)                       # antiderivative of 1/h(u)
    G = sp.integrate(g, x)                           # antiderivative of g(x)
    print("  implicit solution :", H, "=", G + C)
    for e in sp.solve(sp.Eq(H, G + C), u):
        ok = sp.simplify(sp.diff(e, x) - g * h.subs(u, e)) == 0
        text = str(sp.simplify(e))
        if len(text) > 60:
            text = f"<an expression of {len(text)} characters>"
        print("  explicit          : y =", text, "  checks:", ok)

r, K = sp.symbols("r K", positive=True)
cases = [("coffee  T' = -0.09 (T - 24)", 1, -sp.Rational(9, 100) * (u - 24)),
         ("y' = -y^2", 1, -u**2),
         ("logistic  P' = r P (1 - P/K)", r, u * (1 - u / K)),
         ("y' = x^2 / (1 - y^2)", x**2, 1 / (1 - u**2))]
for title, g, h in cases:
    print(title)
    separate(sp.sympify(g), h)
