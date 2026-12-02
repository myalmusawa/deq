# Phase line of an autonomous equation y' = f(y): find the equilibria exactly,
# then classify each one from the sign of f just below and just above it.
import sympy as sp

P = sp.symbols("P", real=True)

def phase_line(f, y, eps=sp.Rational(1, 1000)):
    for c in sorted(sp.solve(f, y), key=float):
        below, above = f.subs(y, c - eps), f.subs(y, c + eps)
        if below > 0 and above < 0:
            kind = "stable"
        elif below < 0 and above > 0:
            kind = "unstable"
        else:
            kind = "semi-stable"
        d = sp.diff(f, y).subs(y, c)                      # f'(c)
        print(f"  {str(c):>14} = {float(c):7.2f}  f' = {float(d):+.4f}  {kind}")

for h in (100, 125):                                      # yearly catch in tonnes
    print(f"h = {h}:")
    phase_line(sp.Rational(1, 2) * P * (1 - P / 1000) - h, P)
