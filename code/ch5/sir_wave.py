# Figure 5.1.1 and Example 5.1.1 -- one dengue wave in the SIR model (illustrative values).
# S' = -beta S I,  I' = beta S I - gamma I,  R' = gamma I  in a town of N = 10000 people.
# gamma = 0.2 per day (a mean infectious period of 5 days) and R0 = beta N / gamma = 2.5.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

N, gamma, R0 = 10_000, 0.2, 2.5
beta = R0 * gamma / N                    # 5e-5 per person per day
S0, I0 = N - 10, 10


def sir(t, u):
    S, I, R = u
    return [-beta * S * I, beta * S * I - gamma * I, gamma * I]


t = np.linspace(0, 120, 481)
sol = solve_ivp(sir, (0, 120), [S0, I0, 0], t_eval=t, rtol=1e-9, atol=1e-9)
S, I, R = sol.y
np.savetxt(DATA / "sir_wave.csv", np.c_[t, S, I, R], delimiter=",",
           header="t,S,I,R", comments="", fmt="%.4f")

k = np.argmax(I)                          # the peak on the grid, then refined:
peak = solve_ivp(sir, (0, 120), [S0, I0, 0], rtol=1e-11, atol=1e-11, dense_output=True)
tp = brentq(lambda s: peak.sol(s)[0] - gamma / beta, t[k] - 2, t[k] + 2)
Sp, Ip, Rp = peak.sol(tp)
z = brentq(lambda z: 1 - z - (S0 / N) * np.exp(-R0 * z), 0.5, 1)   # final share infected
print(f"beta = {beta:.1e} per person per day, gamma/beta = N/R0 = {gamma / beta:.0f}")
print(f"peak on day {tp:.1f}: I = {Ip:.0f}, S = {Sp:.0f}, R = {Rp:.0f}")
print(f"after 120 days: S = {S[-1]:.0f}, I = {I[-1]:.1f}, R = {R[-1]:.0f}")
print(f"final size: {z:.3f} of the town, about {z * N:.0f} people; never infected {N - z * N:.0f}")
print(f"S + I + R stays {N}: largest deviation {np.max(abs(S + I + R - N)):.1e}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.1.1", size=(6.8, 4.2))
ax.plot([0, tp], [N / R0, N / R0], color=GRAY, ls="--", lw=1)
ax.plot([tp, tp], [0, N / R0], color=GRAY, ls=":", lw=1)
ax.plot(t, S, color=TANK, lw=1.8)
ax.plot(t, I, color=EPID, lw=1.8)
ax.plot(t, R, color=FISH, lw=1.8)
ax.plot([tp], [N / R0], "o", color=TANK, ms=4)
ax.plot([tp], [Ip], "o", color=EPID, ms=4)
ax.text(1, N / R0 + 80, f"$S=N/R_0={N / R0:.0f}$", fontsize=8, va="bottom")
ax.text(tp - 0.8, Ip + 90, f"{Ip:.0f}", color=EPID, fontsize=8, ha="right", va="bottom")
ax.text(121, S[-1], "S susceptible", color=TANK, va="center")
ax.text(121, R[-1], "R recovered", color=FISH, va="center")
ax.text(18.4, 2050, "infected I", color=EPID, ha="right", va="center")
ax.set(xlim=(0, 120), ylim=(0, 10400), yticks=range(0, 10001, 2000), xlabel="time $t$ (days)", ylabel="people")
ax.set_xticks([0, tp, 40, 60, 80, 100, 120], ["0", f"{tp:.1f}", "40", "60", "80", "100", "120"])
left(ax)
show(fig)
