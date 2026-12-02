# Direction field of y' = x^2 + y^2, and the solution through (0, 0)
# drawn with Euler's method (Section 1.3) in small steps, both ways.
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

def f(x, y):
    return x**2 + y**2

# 1) the field: a short segment of slope f(x, y) at each grid point
x, y = np.meshgrid(np.linspace(-2.4, 2.4, 17), np.linspace(-2.4, 2.4, 17))
s = f(x, y)
u, v = 1 / np.sqrt(1 + s**2), s / np.sqrt(1 + s**2)   # unit vector (1, s)
fig, ax = plt.subplots(figsize=(2.9, 2.9))
ax.quiver(x, y, u, v, angles="xy", pivot="mid", color="0.55", scale=26,
          headwidth=0, headlength=0, headaxislength=0)

# 2) the solution through (0, 0): Euler steps until it leaves the window
for h in (0.001, -0.001):                  # to the right, then to the left
    xs, ys = [0.0], [0.0]
    while abs(ys[-1]) < 2.5:
        ys.append(ys[-1] + h * f(xs[-1], ys[-1]))
        xs.append(xs[-1] + h)
    ax.plot(xs, ys, color="#8A5A2B", lw=1.6)
    print(f"h = {h:+}: the curve leaves the window at x = {xs[-1]:+.3f}")

ax.set(xlim=(-2.5, 2.5), ylim=(-2.5, 2.5), xlabel="$x$", ylabel="$y$",
       aspect="equal")
out = Path(__file__).resolve().parents[1] / "out" / "ch2"   # code/out/ch2
fig.savefig(out / "x2y2_field.pdf", bbox_inches="tight")
plt.show()
