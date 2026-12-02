# Figure 5.1 of Appendix A (printed as أ.5.1) -- continuing the solution of y' = x^2 + y^2, y(0) = 0 step by step.
# From each point (x, y) we pick the rectangle |s - x| <= a, |t - y| <= b with the longest
# guaranteed interval h = min(a, b/M), where M = (x + a)^2 + (y + b)^2 is the largest slope on it.
# For fixed a the best b is c = sqrt((x + a)^2 + y^2), giving b/M = 1 / (2 (c + y)),
# so the best a solves a = 1 / (2 (c + y)).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
sol = solve_ivp(lambda x, y: [x**2 + y[0]**2], [0, 2.0031], [0.0], rtol=1e-12, atol=1e-12,
                dense_output=True)

def step(x, y):
    g = lambda a: a - 1 / (2 * (np.hypot(x + a, y) + y))
    return brentq(g, 1e-9, 10)

x, y, rows = 0.0, 0.0, []
for k in range(12):
    h = step(x, y)
    rows.append((k, x, y, h))
    print(f"k={k:2d}  x={x:.4f}  y={y:8.4f}  h={h:.4f}")
    x, y = x + h, sol.sol(x + h)[0]
np.savetxt(DATA / "continuation_chain.csv", np.array(rows), delimiter=",",
           header="k,x,y,h", comments="", fmt="%.6f")
print("ratio of the last two steps:", round(rows[-1][3] / rows[-2][3], 3))
print("x after 12 steps:", round(x, 4), " (the solution blows up near 2.0031)")
print("last step / distance left to 2.0031:", round(rows[-1][3] / (2.0031 - rows[-1][1]), 3))

xs = np.linspace(0, 1.985, 400)
np.savetxt(DATA / "continuation_curve.csv", np.c_[xs, sol.sol(xs)[0]], delimiter=",",
           header="x,y", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("A.5.1", size=(6.4, 3.8))
ax.axvline(2.0031, color="0.6", ls="--", lw=1)
ax.text(2.0031, 8.1, "$x\\approx2.003$", ha="center", va="bottom")
c = read(DATA / "continuation_curve.csv")
keep = (c["y"] >= -1) & (c["y"] <= 8.2)
ax.plot(c["x"][keep], c["y"][keep], color=TEAL, lw=1.6)
ch = read(DATA / "continuation_chain.csv")
for k in range(min(12, len(ch["x"]))):
    ax.plot([ch["x"][k], ch["x"][k] + ch["h"][k]], [-0.7, -0.7], lw=3.5,
            color=ORANGE if k % 2 == 0 else "#D9A85B", solid_capstyle="butt")
inside = ch["y"] <= 8
ax.plot(ch["x"][inside], ch["y"][inside], "o", color=ORANGE, ms=4)
for k in range(4):
    ax.text(ch["x"][k] + ch["h"][k] / 2, -0.85, f"$h_{k}$", ha="center", va="top")
ax.set(xlim=(0, 2.15), ylim=(-1.7, 8), xticks=[0, 0.5, 1, 1.5, 2], yticks=range(0, 9, 2), xlabel="$x$", ylabel="$y$")
left(ax)
show(fig)
