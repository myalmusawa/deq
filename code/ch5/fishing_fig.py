# Figure 5.1.4 and Example 5.1.2 -- prey and predator fish (illustrative
# values, in tonnes) when both are fished at the rate e = 0.2 per year:
#   x' = a x - b x y - e x,   y' = -c y + d x y - e y.
# Volterra: over one full cycle the means are  x_mean = (c + e)/d  and
# y_mean = (a - e)/b.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

a, b = 1.0, 0.002        # prey: growth rate per year; loss per tonne of predator per year
c, d = 0.5, 0.0005       # predator: death rate per year; gain per tonne of prey per year
x0, y0 = 800.0, 300.0    # starting stocks (tonnes)


def model(e):
    return lambda t, u: [a * u[0] - b * u[0] * u[1] - e * u[0],
                         -c * u[1] + d * u[0] * u[1] - e * u[1]]


def back_to_start(t, u):  # the prey stock passes x0 again, growing
    return u[0] - x0
back_to_start.direction = 1


t = np.linspace(0, 30, 601)
e = 0.2
sol = solve_ivp(model(e), (0, 60), [x0, y0], t_eval=t, events=back_to_start,
                rtol=1e-10, atol=1e-8, dense_output=True)
x, y = sol.y
t1, t2 = sol.t_events[0][:2]                   # two passages of x = x0 while x grows:
T, s = t2 - t1, np.linspace(t1, t2, 20001)     # one full cycle between them
X, Y = sol.sol(s)
xm, ym = np.trapezoid(X, s) / T, np.trapezoid(Y, s) / T
print(f"fishing e = {e}: period {T:.2f} years; means over a cycle "
      f"x = {xm:.1f}, y = {ym:.1f} (Volterra: {(c + e) / d:.0f}, "
      f"{(a - e) / b:.0f}); predator share {ym / (xm + ym):.1%}")
print(f"   prey between {X.min():.0f} and {X.max():.0f},"
      f" predators between {Y.min():.0f} and {Y.max():.0f}")
np.savetxt(DATA / "fishing.csv", np.c_[t, x, y], delimiter=",",
           header="t,x,y", comments="", fmt="%.3f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.1.4", 1, 1, size=(5.5, 3.6))
xm, ym = (c + e) / d, (a - e) / b                  # Volterra's means over a cycle
ax.axhline(xm, color=FISH, ls="--", lw=1, alpha=0.7)
ax.axhline(ym, color=ORANGE, ls="--", lw=1, alpha=0.7)
ax.plot(t, x, color=FISH, lw=1.8)
ax.plot(t, y, color=ORANGE, lw=1.8)
ax.text(30.4, xm, f"{xm:.0f}", color=FISH, fontsize=8, va="center")
ax.text(30.4, ym, f"{ym:.0f}", color=ORANGE, fontsize=8, va="center")
ax.set(xlim=(0, 30), ylim=(0, 2500), xticks=[0, 10, 20, 30],
       xlabel="$t$ (years)", ylabel="tonnes")
ax.text(5, 2060, "prey x", color=FISH, va="bottom")
ax.text(4.6, 240, "predator y", color=ORANGE, va="top")
left(ax)
show(fig)
