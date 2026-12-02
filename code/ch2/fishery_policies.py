# Case study 2.6: a fixed quota or a fixed effort?  The managers believe
# r = 0.5 and K = 1000 (illustrative), so they choose a quota h = 125 or 100
# tonnes a year, or an effort E = 0.25 (a quarter of the stock each year).
# What happens if the true r is different?
import numpy as np

K = 1000.0

def quota_outcome(r, h):
    d = 1 - 4 * h / (r * K)               # discriminant of r P (1 - P/K) = h
    if d < 0:
        return "collapse"
    P = K / 2 * (1 + np.sqrt(d))          # the stable (upper) equilibrium
    edge = "  (on the edge)" if d == 0 else ""
    return f"P* = {P:5.0f}, catch {h:5.1f}{edge}"

def effort_outcome(r, E):
    P = max(K * (1 - E / r), 0.0)         # stable equilibrium with effort E
    return f"P* = {P:5.0f}, catch {E * P:5.1f}"

for r in (0.3, 0.4, 0.5, 0.6):
    print(f"true r = {r}  (true MSY = {r * K / 4:.0f})")
    print("   quota 125 :", quota_outcome(r, 125))
    print("   quota 100 :", quota_outcome(r, 100))
    print("   effort 0.25:", effort_outcome(r, 0.25))
