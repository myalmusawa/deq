# Figure 5.6.1 -- the case study of Section 5.6: spraying in the compartment model
# S' = -b(t) S I, I' = b(t) S I - g I for a town of N = 10000 with the illustrative
# values of Section 5.1 (g = 0.2 per day, b = 5e-5, R0 = b N / g = 2.5), started
# from (S, I) = (9990, 10). Spraying multiplies b by (1 - p) while it lasts.
# (a) I(t) without spraying, with p = 0.4 for good, and with p = 0.8 for 60 days.
# (b) the people infected within a year when p is kept for good, against p.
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


cases = {"none": run(), "keep04": run(0.4), "temp08": run(0.8, 0, 60)}
for name, (t, S, I) in cases.items():
    d, pk, tot = summary(t, S, I)
    print(f"{name:7s}: peak on day {d:5.1f} with {pk:5.0f} ill; infected in a year {tot:5.0f}")
cols = [cases["none"][0]] + [c[2] for c in cases.values()]
np.savetxt(DATA / "dengue_spray_I.csv", np.column_stack(cols), delimiter=",",
           header="t,none,keep04,temp08", comments="", fmt="%.3f")

ps = np.round(np.arange(0, 0.901, 0.025), 3)
tot = [summary(*run(p))[2] for p in ps]
np.savetxt(DATA / "dengue_spray_final.csv", np.c_[ps, tot], delimiter=",",
           header="p,infected", comments="", fmt="%.4f")
for p, n in zip(ps, tot):
    if abs(p * 40 - round(p * 40)) < 1e-9 and round(p * 40) % 4 == 0:
        print(f"p = {p:.1f}: infected in a year {n:6.0f}")
print(f"threshold 1 - 1/R0 = {1 - g / (b * N):.2f}")

# Step 5: the tail of the wave without spraying, against the 2024 data (Example 4.5.2)
t, S, I = cases["none"]
late = (t > 60) & (t < 90)
rate = -np.polyfit(t[late], np.log(I[late]), 1)[0]
print(f"model tail: I halves every {np.log(2) / rate:.1f} days "
      f"(rate {rate:.3f} per day = g - b S_inf = {g - b * S[-1]:.3f})")
print(f"2024 data, Example 4.5.2: halves every 1.85 months, about {1.85 * 30.4:.0f} days")

# Further reading: Braun's threshold theorem, S0 = rho + nu with rho = g/b = 4000
for nu in (400, 200):
    t, S, I = run(S0=4000 + nu, I0=1, T=3000)
    print(f"S0 = 4000 + {nu}: S ends at {S[-1]:.0f}, {4000 - S[-1]:.0f} below 4000; "
          f"{4000 + nu - S[-1]:.0f} fell ill (2 nu = {2 * nu})")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.6.1", 1, 2, size=(10, 3.8))
t = cases["none"][0]
for (name, c), col, lab in zip(cases.items(), (EPID, TEAL, ORANGE),
                               ("no spraying", "p = 0.4 for good", "p = 0.8 for 60 days")):
    ax[0].plot(t, c[2], color=col, lw=1.8, label=lab)
ax[0].axvspan(0, 60, color="0.9")
ax[0].set(xlim=(0, 200), ylim=(0, 2500), xlabel="day", ylabel="ill, I")
ax[0].legend(fontsize=8, frameon=False)
left(ax[0])
ax[1].plot(ps, tot, "o-", color=EPID, ms=3)
ax[1].axvline(0.6, color=GRAY, ls="--")
ax[1].set(xlim=(0, 0.9), ylim=(0, 9500), xlabel="p", ylabel="infected in a year")
left(ax[1])
show(fig)
