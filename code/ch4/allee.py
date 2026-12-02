# Figure 4.3.2 -- logistic growth and growth with an Allee threshold (illustrative values):
#   logistic:  P' = r P (1 - P/K)
#   Allee:     P' = r P (1 - P/K) (P - A)/(K - A),   r = 0.5 per year, K = 1000 t, A = 100 t.
# The extra factor is 1 at K, 0 at the threshold A and negative below it.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch4"
r, K, A = 0.5, 1000.0, 100.0
logi = lambda P: r * P * (1 - P / K)
allee = lambda P: r * P * (1 - P / K) * (P - A) / (K - A)
P = np.linspace(0, 1100, 1101)
np.savetxt(DATA / "allee_rates.csv", np.c_[P, logi(P), allee(P)], delimiter=",",
           header="P,logistic,allee", comments="", fmt="%.4f")
for P0 in (60, 90, 110, 300):
    s = solve_ivp(lambda t, y: [allee(y[0])], [0, 40], [P0], dense_output=True, rtol=1e-9, atol=1e-9)
    t = np.linspace(0, 40, 401)
    np.savetxt(DATA / f"allee_P{P0}.csv", np.c_[t, s.sol(t)[0]], delimiter=",", header="t,P",
               comments="", fmt="%.4f")
    print(f"P0 = {P0}: P(10) = {s.sol(10)[0]:.1f}, P(20) = {s.sol(20)[0]:.1f}, P(30) = {s.sol(30)[0]:.1f}")
Pm = P[np.argmax(allee(P))]
print(f"largest Allee growth {allee(Pm):.1f} t/yr at P = {Pm:.0f}; logistic {logi(500):.1f} at 500")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, [
        "allee_P110.csv", "allee_P300.csv", "allee_P60.csv",
        "allee_P90.csv", "allee_rates.csv"])
