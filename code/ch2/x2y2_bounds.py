# Figure 2.1.4 -- the solution of y' = x^2 + y^2, y(0) = 0 lies between
# z = tan(x - 1) (from x = 1) and w = a tan(a x) with a = sqrt(pi/2),
# so it cannot blow up before a = 1.2533 and must blow up before 1 + pi/2.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
TOP = 9.0                                         # top of the window

big = lambda x, y: y[0] - 1e6
big.terminal = True
s = solve_ivp(lambda x, y: [x**2 + y[0]**2], [0, 3], [0.0], events=big,
              rtol=1e-12, atol=1e-12, dense_output=True)
xstar = s.t_events[0][0]
x = np.linspace(0, xstar, 4000)
y = s.sol(x)[0]
keep = y <= TOP + 0.5
np.savetxt(DATA / "x2y2_solution.csv", np.c_[x[keep], y[keep]], delimiter=",",
           header="x,y", comments="", fmt="%.5f")

a = np.sqrt(np.pi / 2)
x = np.linspace(0, a, 4000, endpoint=False)
w = a * np.tan(a * x)
np.savetxt(DATA / "x2y2_upper.csv", np.c_[x[w <= TOP + 0.5], w[w <= TOP + 0.5]],
           delimiter=",", header="x,y", comments="", fmt="%.5f")
x = np.linspace(1, 1 + np.pi / 2, 4000, endpoint=False)
z = np.tan(x - 1)
np.savetxt(DATA / "x2y2_lower.csv", np.c_[x[z <= TOP + 0.5], z[z <= TOP + 0.5]],
           delimiter=",", header="x,y", comments="", fmt="%.5f")

print(f"y(1)                    = {s.sol(1.0)[0]:.4f}")
print(f"no blow-up before a     = {a:.4f}")
print(f"blow-up (y = 1e6) near  = {xstar:.4f}")
print(f"blow-up before 1 + pi/2 = {1 + np.pi / 2:.4f}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.1.4", size=(6.4, 4))
up, low, sol = (read(DATA / f"x2y2_{n}.csv") for n in ("upper", "lower", "solution"))
ax.plot(up["x"], up["y"], color=BLUE, ls="--", lw=1.6)
ax.plot(low["x"], low["y"], color=ORANGE, ls="--", lw=1.6)
ax.plot(sol["x"], sol["y"], color=COFFEE, lw=2.2)
ax.axvline(np.sqrt(np.pi / 2), color=BLUE, ls=":", lw=1.4)
ax.axvline(1 + np.pi / 2, color=ORANGE, ls=":", lw=1.4)
box = dict(fc="white", ec="none", pad=1)
ax.text(1.2, 6.4, "$w=a\\tan ax$", color=BLUE, ha="right", va="center", bbox=box)
ax.text(1.93, 6.4, "$y(x)$", color=COFFEE, ha="right", va="center", bbox=box)
ax.text(2.12, 1.45, "$z=\\tan(x-1)$", color=ORANGE, va="top", bbox=box)
ax.text(1.27, 8.4, "$\\sqrt{\\pi/2}$", color=BLUE, fontsize=8, va="center", bbox=box)
ax.text(2.55, 8.4, "$1+\\pi/2$", color=ORANGE, fontsize=8, ha="right", va="center", bbox=box)
ax.set(xlim=(0, 3), ylim=(0, 9), xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=range(0, 9, 2), xlabel="$x$", ylabel="$y$")
left(ax)
show(fig)
