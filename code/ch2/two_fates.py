# Figure 2.1.3 -- Example 2.1.2: y' = y^2 - x.  Solutions starting above
# y(0) = 0.729... shoot upwards; those starting below fall and then follow
# the lower branch of the parabola y^2 = x.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
f = lambda x, y: y**2 - x

# axes: x in [-1, 9] drawn 9.4 cm wide, y in [-3.5, 3] drawn 5.8 cm high
px, py, L = 9.4 / 10, 5.8 / 6.5, 0.26
xx, yy = np.meshgrid(np.arange(-0.6, 9, 0.6), np.arange(-3.3, 3, 0.45))
s = f(xx, yy)
n = np.hypot(px, py * s)
du, dv = L / n, L * s / n
np.savetxt(DATA / "fates_field.csv", np.c_[(xx - du / 2).ravel(), (yy - dv / 2).ravel(),
           du.ravel(), dv.ravel()], delimiter=",", header="x,y,u,v", comments="", fmt="%.5f")

out = lambda x, y: abs(y[0]) - 3.4            # stop when the curve leaves the window
out.terminal = True
for y0 in (-1.5, 0.0, 0.5, 0.7290, 0.7291, 1.0, 1.6):
    s = solve_ivp(lambda x, y: [f(x, y[0])], [0, 9], [y0], events=out,
                  rtol=1e-11, atol=1e-12, dense_output=True)
    x = np.linspace(0, s.t[-1], 400)
    np.savetxt(DATA / f"fates_y0_{y0:+.4f}.csv", np.c_[x, s.sol(x)[0]],
               delimiter=",", header="x,y", comments="", fmt="%.5f")
    print(f"y(0) = {y0:+.4f}: ends at x = {s.t[-1]:.3f}, y = {s.y[0, -1]:+.3f}")

# the separating value, by bisection on the fate of the solution
lo, hi = 0.0, 1.5
for _ in range(45):
    m = (lo + hi) / 2
    s = solve_ivp(lambda x, y: [f(x, y[0])], [0, 12], [m], events=out, rtol=1e-11, atol=1e-12)
    lo, hi = (lo, m) if s.y[0, -1] > 0 else (m, hi)
print(f"separating value y(0) = {lo:.6f}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.1.3", size=(7, 4.4))
field(ax, DATA / "fates_field.csv")
tt = np.linspace(-3.5, 3, 80)
ax.plot(tt**2, tt, color=TEAL, ls="--", lw=1.6)
for path in sorted(DATA.glob("fates_y0_*.csv")):
    y0 = float(path.stem.split("_")[-1])
    d = read(path)
    bold = y0 in (0.729, 0.7291)
    ax.plot(d["x"], d["y"], color=FISH if y0 <= 0.729 else EPID, lw=2.2 if bold else 1.6)
box = dict(fc="white", ec="none", pad=0.5)
ax.text(7.9, 2.4, "$y^2=x\\ (y'=0)$", color=TEAL, fontsize=8, ha="center", va="center", bbox=box)
ax.text(2.7, 0.3, "$y'<0$", fontsize=8, ha="center", va="center", bbox=box)
ax.text(4.7, 2.75, "$y'>0$", fontsize=8, ha="center", va="center", bbox=box)
ax.set(xlim=(-1, 9), ylim=(-3.5, 3), xticks=[2, 4, 6, 8], yticks=[-3, -2, -1, 1, 2])
middle(ax)
show(fig)
