import sympy as sp

P, r, K, h = sp.symbols("P r K h", positive=True)
g = r * P * (1 - P / K)                  # natural growth of the stock

Pm = sp.solve(sp.diff(g, P), P)[0]       # where the growth is largest
print("max growth at P =", Pm, "   value =", sp.factor(g.subs(P, Pm)))

eqs = sp.solve(sp.Eq(g, h), P)           # equilibria: growth = harvest
for e in eqs:                            # one per line: the formulas are long
    print("equilibrium:", e)

for hv in (100, 125, 150):               # r = 0.5 per year, K = 1000 tonnes
    vals = {sp.N(e.subs({r: sp.Rational(1, 2), K: 1000, h: hv}), 5) for e in eqs}
    print(f"h = {hv}:", sorted(vals, key=str))
