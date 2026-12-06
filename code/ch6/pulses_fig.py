# Figure 6.6.1 -- the car x'' + 2x' + 5x = f_eps from rest, for pulses of
# total impulse 1 and lengths eps = 1, 0.5, 0.1 (Example 6.6.2), with the
# impulse response g = exp(-t) sin(2t)/2.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch6"
DATA.mkdir(parents=True, exist_ok=True)

def S(t):                        # step response (Example 6.6.1), zero for t < 0
    t = np.maximum(t, 0)
    return (1 - np.exp(-t) * (np.cos(2 * t) + 0.5 * np.sin(2 * t))) / 5

t = np.linspace(0, 6, 601)
g = 0.5 * np.exp(-t) * np.sin(2 * t)
cols = [t, g]
for eps in (1.0, 0.5, 0.1):
    x = (S(t) - S(t - eps)) / eps
    cols.append(x)
    print(f"eps = {eps}: peak {x.max():.4f} at t = {t[x.argmax()]:.2f}, "
          f"largest gap from g {np.abs(x - g).max():.4f}")
print(f"g: peak {g.max():.4f} at t = {t[g.argmax()]:.2f}")
np.savetxt(DATA / "green_pulses.csv", np.c_[cols].T, delimiter=",",
           header="t,g,e1,e05,e01", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("6.6.1", 1, 1, size=(5.5, 3.4))
for c, lab, col in zip(cols[2:], ("eps = 1", "eps = 0.5", "eps = 0.1"),
                       (GRAY, ORANGE, TANK)):
    a.plot(t, c, color=col, lw=1.4, label=lab)
a.plot(t, g, color="k", lw=1, ls="--", label="g")
a.set(xlabel="t (s)", ylabel="x", xlim=(0, 6))
a.legend(fontsize=8, frameon=False)
left(a)
show(fig)
