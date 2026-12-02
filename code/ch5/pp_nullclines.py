# Figure 5.2.1 and Examples 5.2.1 and 5.2.3 -- the nullclines of the predator-prey
# system (5.1.2) split the quadrant into four regions; the field at one point
# of each region shows the turning, counterclockwise around (c/d, a/b).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

a, b, c, d = 1.0, 0.002, 0.5, 0.0005     # illustrative values of Section 5.1


def F(t, u):
    x, y = u
    return [a * x - b * x * y, -c * y + d * x * y]


# the field at one point in each region (Example 5.2.1); the book's plot is
# 9.4 cm wide for 3000 tonnes and 5.6 cm high for 1200 tonnes
SX, SY = 3000 / 9.4, 1200 / 5.6
pts = [(1500, 250), (1500, 750), (500, 750), (500, 250)]
rows = []
for x, y in pts:
    f, g = F(0, [x, y])
    s = 0.8 / np.hypot(f / SX, g / SY)    # every arrow 0.8 cm long on the page
    rows.append([x, y, f, g, s * f, s * g])
    print(f"at ({x}, {y}): x' = {f:+7.1f}, y' = {g:+7.1f}")
np.savetxt(DATA / "pp_vectors.csv", rows, delimiter=",", comments="",
           header="x,y,f,g,u,v", fmt="%.4f")

# one orbit, from (800, 300) as in Figure 5.1.3
t = np.linspace(0, 9.2, 600)
sol = solve_ivp(F, (0, 9.2), [800, 300], t_eval=t, rtol=1e-10, atol=1e-8)
np.savetxt(DATA / "pp_orbit.csv", np.c_[t, sol.y.T], delimiter=",",
           header="t,x,y", comments="", fmt="%.4f")
print(f"equilibria: (0, 0) and (c/d, a/b) = ({c / d:.0f}, {a / b:.0f})")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.2.1", size=(6.4, 3.9))
ax.axhline(a / b, color=ORANGE, ls="--", lw=1.4)
ax.axvline(c / d, color=BLUE, ls="--", lw=1.4)
ax.plot(sol.y[0], sol.y[1], color=TEAL, lw=1.2, alpha=0.5)
for x, y, f, g, u, v in rows:
    ax.annotate("", xy=(x + u, y + v), xytext=(x, y),
                arrowprops=dict(arrowstyle="->", color=INK, lw=1.6))
    ax.plot(x, y, "o", color=INK, ms=3)
ax.plot(c / d, a / b, "o", color=INK, ms=5)
ax.text(2950, a / b + 20, "$x'=0$", color=ORANGE, ha="right", va="bottom")
ax.text(c / d + 30, 1180, "$y'=0$", color=BLUE, va="top")
ax.set(xlim=(0, 3000), ylim=(0, 1200), xlabel="prey $x$ (tonnes)",
       ylabel="predator $y$ (tonnes)")
left(ax)
show(fig)
