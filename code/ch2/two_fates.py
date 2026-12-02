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

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, [
        "fates_field.csv", "fates_y0_+0.0000.csv",
        "fates_y0_+0.5000.csv", "fates_y0_+0.7290.csv",
        "fates_y0_+0.7291.csv", "fates_y0_+1.0000.csv",
        "fates_y0_+1.6000.csv", "fates_y0_-1.5000.csv"])
