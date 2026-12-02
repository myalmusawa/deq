# Figure 3.4.2 -- a logistic stock whose carrying capacity changes with the seasons
# (illustrative values): P' = r P - (r / K(t)) P^2,  K(t) = 1000 / (1 + 0.2 sin 2 pi t),  r = 0.5.
# This is a Bernoulli equation; u = 1/P turns it into u' + r u = r / K(t), whose steady periodic
# part is (1 + a sin(2 pi t - phi)) / 1000 with a = 0.2 r / sqrt(r^2 + 4 pi^2), tan phi = 2 pi / r.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch3"
DATA.mkdir(parents=True, exist_ok=True)
r, w = 0.5, 2 * np.pi
K = lambda t: 1000 / (1 + 0.2 * np.sin(w * t))
a, phi = 0.2 * r / np.hypot(r, w), np.arctan(w / r)
steady = lambda t: (1 + a * np.sin(w * t - phi)) / 1000

def P(t, P0):                                   # exact solution from the formula for u
    return 1 / (steady(t) + (1 / P0 - steady(0)) * np.exp(-r * t))

print(f"K swings between {K(0.75):.0f} and {K(0.25):.0f}")
print(f"P swings between {1 / steady(0.25 + phi / w):.0f} and {1 / steady(0.75 + phi / w):.0f},"
      f" {phi / w * 12:.1f} months behind")
num = solve_ivp(lambda t, y: [r * y[0] - r / K(t) * y[0]**2], [0, 5], [300],
                rtol=1e-11, atol=1e-11).y[0, -1]
print(f"P(5) from 300: formula {P(5, 300):.4f}, numerical {num:.4f}")

t = np.linspace(0, 8, 1601)
np.savetxt(DATA / "seasonal_fish.csv", np.c_[t, K(t), P(t, 300), P(t, 1250)],
           delimiter=",", header="t,K,P300,P1250", comments="", fmt="%.4f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("3.4.2", size=(6.4, 3.6))
d = read(DATA / "seasonal_fish.csv")
ax.plot(d["t"], d["K"], color="0.55", ls="--", lw=1.2)
for col in ("P300", "P1250"):
    ax.plot(d["t"], d[col], color=FISH, lw=2)
ax.text(6.3, 1255, "$K(t)$", fontsize=8, va="bottom")
ax.set(xlim=(0, 8), ylim=(0, 1400), xticks=[0, 2, 4, 6, 8], yticks=[0, 500, 833, 1000, 1250], xlabel="$t$", ylabel="$P$")
left(ax)
show(fig)
