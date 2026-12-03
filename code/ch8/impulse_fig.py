# Figure 8.5.1 -- the car x'' + 2x' + 5x = f from rest:
# (a) f = delta_eps(t), a push of height 1/eps for eps seconds, for three eps,
#     and the impulse response g(t) = e^{-t} sin(2t) / 2 that they approach;
# (b) one blow at t = 0, then a second blow of size e^{-pi/2} at t = pi/2
#     (Example 8.5.2): after it the car stands still.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
g = lambda u: 0.5 * np.exp(-u) * np.sin(2 * u) * (u >= 0)
step = lambda u: (0.2 * (1 - np.exp(-u) * (np.cos(2 * u) + 0.5 * np.sin(2 * u)))
                  * (u >= 0))                    # response to U(t)
t = np.linspace(0, 6, 1201)
cols = [t, g(t)]
for eps in (1.0, 0.5, 0.1):                       # (step(t) - step(t-eps)) / eps
    x = (step(t) - step(t - eps)) / eps
    cols.append(x)
    gap = np.abs(x - g(t)).max()
    print(f"eps = {eps}: largest gap from g on [0, 6] = {gap:.4f}")
A = np.exp(-np.pi / 2)
two = g(t) + A * g(t - np.pi / 2)
after = np.abs(two[t > np.pi / 2]).max()
print(f"second blow {A:.4f}; after it |x| <= {after:.1e}")
np.savetxt(DATA / "impulse.csv", np.c_[tuple(cols + [two])], delimiter=",",
           header="t,g,e1,e05,e01,two", comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("8.5.1", 1, 2, size=(9, 3.3))
for x, eps, col in zip(cols[2:], (1.0, 0.5, 0.1), (ORANGE, TEAL, BLUE)):
    a.plot(t, x, color=col, lw=1.0, label=f"eps = {eps}")
a.plot(t, g(t), color=CAR, lw=1.4, ls="--", label="g(t)")
a.set(xlabel="t", ylabel="x", title="(a) shorter and taller pushes")
a.legend(fontsize=7)
b.plot(t, g(t), color=GRAY, ls="--", lw=0.9, label="one blow")
b.plot(t, two, color=CAR, lw=1.4, label="two blows")
b.set(xlabel="t", title="(b) a second blow at pi/2")
b.legend(fontsize=7)
left(a); left(b)
show(fig)
