# Figure 6.2.1 -- the car x'' + c x' + 5x = 0 (illustrative values of Example 1.3.3):
# the two roots of r^2 + c r + 5 = 0 as c grows from 0 to 6, and the motion from
# x(0) = 0.1 m, x'(0) = 0 for c = 2, 2 sqrt(5) and 6 (Table 6.2.1).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch6"
DATA.mkdir(parents=True, exist_ok=True)

k, x0 = 5.0, 0.1
cc = 2 * np.sqrt(k)                                    # critical damping
for c in (0, 2, cc, 6):
    print(f"c = {c:.3f}: roots {np.round(np.roots([1, c, k]), 4)}")
ca = np.linspace(0, cc, 201)                           # complex pair: on |r| = sqrt(5)
arc = np.c_[ca, -ca / 2, np.sqrt(np.maximum(k - ca**2 / 4, 0))]
cb = np.linspace(cc, 6, 201)                           # two real roots
real = np.c_[cb, (-cb + np.sqrt(cb**2 - 4 * k)) / 2, (-cb - np.sqrt(cb**2 - 4 * k)) / 2]
print(f"|r| on the arc: from {np.hypot(*arc[0, 1:]):.4f} to {np.hypot(*arc[-1, 1:]):.4f}")
np.savetxt(DATA / "car_locus_arc.csv", arc, delimiter=",", header="c,re,im",
           comments="", fmt="%.5f")
np.savetxt(DATA / "car_locus_real.csv", real, delimiter=",", header="c,rplus,rminus",
           comments="", fmt="%.5f")

# the decay rate of the slower term, min |Re r|, is largest at c = 2 sqrt(5)
c = np.linspace(0.01, 8, 800)
slow = np.array([min(abs(np.roots([1, ci, k]).real)) for ci in c])
print(f"slowest term decays fastest at c = {c[slow.argmax()]:.2f}, "
      f"rate {slow.max():.3f} per second (sqrt(5) = {np.sqrt(k):.3f})")

t = np.linspace(0, 5, 501)
x2 = np.exp(-t) * (0.1 * np.cos(2 * t) + 0.05 * np.sin(2 * t))
xc = 0.1 * (1 + np.sqrt(k) * t) * np.exp(-np.sqrt(k) * t)
x6 = 0.125 * np.exp(-t) - 0.025 * np.exp(-5 * t)
for name, x in (("c = 2", x2), ("critical", xc), ("c = 6", x6)):
    print(f"{name:9s} x(1) = {x[100]:.4f} m, x(3) = {x[300]:.4f} m, "
          f"lowest value {x.min():+.4f} m")
np.savetxt(DATA / "car_three.csv", np.c_[t, x2, xc, x6], delimiter=",",
           header="t,c2,ccrit,c6", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("6.2.1", 1, 2, size=(10, 3.9))
ax[0].plot(arc[:, 1], arc[:, 2], color=CAR, lw=1.8)
ax[0].plot(arc[:, 1], -arc[:, 2], color=CAR, lw=1.8)
ax[0].plot(real[:, 1], 0 * real[:, 1], color=ORANGE, lw=2.4)
ax[0].plot(real[:, 2], 0 * real[:, 2], color=ORANGE, lw=2.4)
for c in (0, 2, cc, 6):
    rr = np.roots([1, c, k])
    ax[0].plot(rr.real, rr.imag, "o", color=INK, ms=4)
ax[0].axhline(0, color=GRAY, lw=0.6); ax[0].axvline(0, color=GRAY, lw=0.6)
ax[0].set(xlim=(-5.5, 1), ylim=(-2.8, 2.8), aspect="equal", xlabel="Re r", ylabel="Im r")
ax[1].plot(t, x2, color=TEAL, lw=1.6, label="c = 2")
ax[1].plot(t, xc, color=ORANGE, lw=1.8, label="c = 2 sqrt 5")
ax[1].plot(t, x6, color=CAR, lw=1.6, ls="--", label="c = 6")
ax[1].axhline(0, color=GRAY, lw=0.6)
ax[1].set(xlim=(0, 5), ylim=(-0.03, 0.105), xlabel="$t$ (s)", ylabel="$x$ (m)")
ax[1].legend(fontsize=8, frameon=False)
left(ax[1])
show(fig)
