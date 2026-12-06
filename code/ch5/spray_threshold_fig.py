# Figure 5.6.2 -- the case study of Section 5.6: the people infected within a
# year when spraying of strength p is kept for good, against p, in the model
# S' = -b(1-p) S I, I' = b(1-p) S I - g I (N = 10000, g = 0.2 per day,
# b = 5e-5, R0 = 2.5, from (S, I) = (9990, 10)); the threshold is 1 - 1/R0.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)
N, g, b = 10000, 0.2, 5e-5


def run(p=0.0, on=0.0, off=np.inf, S0=9990.0, I0=10.0, T=365.0):
    """Return times, S, I for spraying of strength p between days on and off."""
    def f(t, u):
        bt = b * (1 - p) if on <= t < off else b
        return [-bt * u[0] * u[1], bt * u[0] * u[1] - g * u[1]]
    br = [x for x in (on, off) if 0 < x < T]          # integrate piece by piece
    t = np.linspace(0, T, int(T * 10) + 1)
    S, I = [], []
    edges = [0.0] + br + [T]
    u = [S0, I0]
    for a, z in zip(edges[:-1], edges[1:]):
        tt = t[(t >= a) & (t <= z)]
        s = solve_ivp(f, (a, z), u, t_eval=tt, rtol=1e-10, atol=1e-8)
        k = 1 if S else 0                             # do not repeat the shared time
        S += list(s.y[0][k:]); I += list(s.y[1][k:])
        u = [s.y[0][-1], s.y[1][-1]]
    return t, np.array(S), np.array(I)


def summary(t, S, I):
    k = I.argmax()
    return t[k], I[k], S[0] + I[0] - S[-1]      # peak day, peak, ever infected


ps = np.round(np.arange(0, 0.901, 0.025), 3)
tot = [summary(*run(p))[2] for p in ps]
np.savetxt(DATA / "dengue_spray_final.csv", np.c_[ps, tot], delimiter=",",
           header="p,infected", comments="", fmt="%.4f")
for p, n in zip(ps, tot):
    if abs(p * 40 - round(p * 40)) < 1e-9 and round(p * 40) % 4 == 0:
        print(f"p = {p:.1f}: infected in a year {n:6.0f}")
print(f"threshold 1 - 1/R0 = {1 - g / (b * N):.2f}")


# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b2 = figure("5.6.2", 1, 1, size=(5.5, 3.6))
b2.plot(ps, tot, "o-", color=EPID, ms=3)
b2.axvline(0.6, color=GRAY, ls="--")
b2.set(xlim=(0, 0.9), ylim=(0, 9500), xlabel="p", ylabel="infected in a year")
left(b2)
show(fig)
