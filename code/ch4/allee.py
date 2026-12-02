# Figure 4.3.3 -- logistic growth and growth with an Allee threshold (illustrative values):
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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("4.3.3", 1, 2, size=(9.4, 3.8))
L, R = ax
for P in (100, 1000):
    L.axhline(P, color="0.75", ls="--", lw=1)
for P0 in (60, 90, 110, 300):
    d = read(DATA / f"allee_P{P0}.csv")
    L.plot(d["t"], d["P"], color=FISH, lw=1.8)
L.text(30, 105, "$A$", fontsize=8, va="bottom")
L.set(xlim=(0, 40), ylim=(0, 1080), xticks=range(0, 41, 10), yticks=[0, 100, 500, 1000], xlabel="$t$", ylabel="$P$")
r = read(DATA / "allee_rates.csv")
keep = r["P"] <= 1060
R.axhline(0, color="0.6", lw=1)
R.plot(r["P"][keep], r["logistic"][keep], color=FISH, alpha=0.5, ls="--", lw=1.6)
R.plot(r["P"][keep], r["allee"][keep], color=FISH, lw=2)
R.plot([0, 1000], [0, 0], "o", color=FISH, ms=5)
R.plot([100], [0], "o", mfc="white", mec=FISH, mew=1.3, ms=5)
R.annotate("", xy=(20, -14), xytext=(85, -14), arrowprops=dict(arrowstyle="->", color=FISH, lw=1.4))
R.annotate("", xy=(960, -14), xytext=(120, -14), arrowprops=dict(arrowstyle="->", color=FISH, lw=1.4))
R.text(500, 126, "logistic", color=FISH, alpha=0.7, fontsize=8, ha="center", va="bottom")
R.text(690, 72, "with a threshold", color=FISH, fontsize=8, ha="center", va="bottom")
R.set(xlim=(0, 1100), ylim=(-40, 140), xticks=[0, 100, 500, 1000], yticks=[0, 50, 100], xlabel="$P$", ylabel="$P'$")
for x in ax:
    left(x)
show(fig)
