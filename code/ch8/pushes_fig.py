# Figure 8.5.1 -- the car x'' + 2x' + 5x = delta_eps(t) from rest: a push of
# height 1/eps for eps seconds, for three eps, and the impulse response
# g(t) = e^{-t} sin(2t) / 2 that the motions approach (Theorem 8.5.2).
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
np.savetxt(DATA / "impulse_eps.csv", np.c_[tuple(cols)], delimiter=",",
           header="t,g,e1,e05,e01", comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("8.5.1", 1, 1, size=(5.5, 3.3))
for x, eps, col in zip(cols[2:], (1.0, 0.5, 0.1), (ORANGE, TEAL, BLUE)):
    a.plot(t, x, color=col, lw=1.0, label=f"eps = {eps}")
a.plot(t, g(t), color=CAR, lw=1.4, ls="--", label="g(t)")
a.set(xlabel="t", ylabel="x")
a.legend(fontsize=7)
left(a)
show(fig)
