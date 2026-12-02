# Figure 3.1.2 -- exact solutions of the harvested fish model P' = 0.5 P (1 - P/1000) - 100.
# Separation with partial fractions gives (P - b)/(P - a) = q e^(-lam t), where
# a, b = 500 -+ 100 sqrt(5) are the equilibria, lam = 0.0005 (b - a) and q = (P0 - b)/(P0 - a).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch3"
DATA.mkdir(parents=True, exist_ok=True)
a, b = 500 - 100 * np.sqrt(5), 500 + 100 * np.sqrt(5)
lam = 0.0005 * (b - a)
print(f"a = {a:.3f}, b = {b:.3f}, lam = {lam:.6f}, b/a = {b / a:.6f}")

def P(t, P0):
    Q = (P0 - b) / (P0 - a) * np.exp(-lam * t)
    return (b - a * Q) / (1 - Q)

def time_to(P0, P1):
    return np.log(((P0 - b) / (P0 - a)) / ((P1 - b) / (P1 - a))) / lam

for P0 in (250, 270, 275):
    print(f"from {P0}: the stock is gone after {time_to(P0, 0):.2f} years")
print(f"from 280: it reaches 700 after {time_to(280, 700):.2f} years")

# check the formula against an accurate numerical solution
f = lambda t, y: [0.5 * y[0] * (1 - y[0] / 1000) - 100]
num = solve_ivp(f, [0, 8], [250], rtol=1e-11, atol=1e-11, t_eval=[8]).y[0, 0]
print(f"P(8) from 250: formula {P(8, 250):.6f}, numerical {num:.6f}")

t = np.linspace(0, 40, 801)
for P0 in (250, 270, 275, 280, 300, 600, 950):
    T = np.append(t[t < time_to(P0, 0)], time_to(P0, 0)) if P0 < a else t
    np.savetxt(DATA / f"fish_exact_{P0}.csv", np.c_[T, np.maximum(P(T, P0), 0)],
               delimiter=",", header="t,P", comments="", fmt="%.5f")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, [
        "fish_exact_250.csv", "fish_exact_270.csv",
        "fish_exact_275.csv", "fish_exact_280.csv",
        "fish_exact_300.csv", "fish_exact_600.csv",
        "fish_exact_950.csv"])
