# Figure 5.4.1 -- Euler's method on the car without a damper, x' = v, v' = -5x,
# x(0) = 0.1, v(0) = 0 (illustrative values of Example 1.3.3), with h = 0.05 for
# 112 steps (two periods): the computed states spiral out of the exact ellipse.
# Also the two hand steps of Example 5.4.2 (worn damper, h = 0.1).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)


def euler(f, u0, h, n):
    u = [np.array(u0, float)]
    for k in range(n):
        u.append(u[-1] + h * f(u[-1]))     # every component from the old state
    return np.array(u)


# Example 5.4.2: the worn damper, two steps of h = 0.1
worn = lambda u: np.array([u[1], -5 * u[0] - 2 * u[1]])
u = euler(worn, [0.1, 0], 0.1, 2)
t = 0.2
ex = np.exp(-t) * np.array([0.1 * np.cos(2 * t) + 0.05 * np.sin(2 * t), -0.25 * np.sin(2 * t)])
print("Example 5.4.2: Euler", np.round(u[1], 4), np.round(u[2], 4),
      " exact at t = 0.2:", np.round(ex, 5), " errors:", np.round(u[2] - ex, 4))

# The car without a damper
free = lambda u: np.array([u[1], -5 * u[0]])
h, n = 0.05, 112
u = euler(free, [0.1, 0], h, n)
tk = h * np.arange(n + 1)
E = u[:, 1]**2 / 2 + 5 * u[:, 0]**2 / 2
print(f"energy factor per step 1 + 5h^2 = {1 + 5 * h**2}; after {n} steps "
      f"(t = {tk[-1]:.1f} s) E/E(0) = {E[-1] / E[0]:.2f}")
print(f"largest |x| in the last period: {abs(u[56:, 0]).max():.3f} m (exact: 0.1)")
s = np.linspace(0, 2 * np.pi, 400)                 # the exact ellipse 5x^2 + v^2 = 0.05
tt = np.linspace(0, tk[-1], 600)                   # and the exact x(t)
np.savetxt(DATA / "euler_free.csv", np.c_[tk, u], delimiter=",",
           header="t,x,v", comments="", fmt="%.6f")
np.savetxt(DATA / "euler_free_ellipse.csv",
           np.c_[0.1 * np.cos(s), -0.1 * np.sqrt(5) * np.sin(s)],
           delimiter=",", header="x,v", comments="", fmt="%.6f")
np.savetxt(DATA / "euler_free_exact.csv", np.c_[tt, 0.1 * np.cos(np.sqrt(5) * tt)],
           delimiter=",", header="t,x", comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.4.1", 1, 2, size=(10, 4))
ax[0].plot(0.1 * np.cos(s), -0.1 * np.sqrt(5) * np.sin(s), color=CAR, lw=1.8)
ax[0].plot(u[:, 0], u[:, 1], "-o", color=ORANGE, ms=2, lw=0.8)
ax[0].set(xlim=(-0.22, 0.22), ylim=(-0.5, 0.5), xlabel="$x$", ylabel="$v$")
middle(ax[0])
ax[1].plot(tt, 0.1 * np.cos(np.sqrt(5) * tt), color=CAR, lw=1.8, label="exact")
ax[1].plot(tk, u[:, 0], "o", color=ORANGE, ms=2, label="Euler, h = 0.05")
ax[1].legend(fontsize=8, frameon=False)
ax[1].set(xlim=(0, 5.6), ylim=(-0.22, 0.22), xlabel="$t$ (s)", ylabel="$x$ (m)")
left(ax[1])
show(fig)
