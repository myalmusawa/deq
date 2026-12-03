# Figure 6.6.1 -- (a) the car x'' + 2x' + 5x = f_eps from rest, for pulses of total
# impulse 1 and lengths eps = 1, 0.5, 0.1 (Example 6.6.2), with the impulse response
# g = exp(-t) sin(2t)/2; (b) Green's function of the taut string -u'' = f,
# u(0) = u(1) = 0, for point loads at s = 0.2, 0.5, 0.8, and the uniform load.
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

x = np.linspace(0, 1, 201)
G = lambda x, s: np.where(x <= s, x * (1 - s), s * (1 - x))
rows = [x] + [G(x, s) for s in (0.2, 0.5, 0.8)] + [x * (1 - x) / 2]
np.savetxt(DATA / "green_string.csv", np.c_[rows].T, delimiter=",",
           header="x,s02,s05,s08,uniform", comments="", fmt="%.5f")
print("string: G(s, s) = s(1 - s), largest at s = 0.5: 0.25; uniform load peak 0.125")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("6.6.1", 1, 2, size=(9, 3.4))
for c, lab, col in zip(cols[2:], ("eps = 1", "eps = 0.5", "eps = 0.1"),
                       (GRAY, ORANGE, TANK)):
    a.plot(t, c, color=col, lw=1.4, label=lab)
a.plot(t, g, color="k", lw=1, ls="--", label="g")
a.set(xlabel="t (s)", ylabel="x", xlim=(0, 6))
a.legend(fontsize=8, frameon=False)
for r, col in zip(rows[1:4], (TANK, ORANGE, GRAY)):
    b.plot(x, -r, color=col, lw=1.4)
b.plot(x, -rows[4], color="k", lw=1, ls="--", label="uniform load")
b.set(xlabel="x", ylabel="-u (string hangs down)", xlim=(0, 1))
b.legend(fontsize=8, frameon=False)
left(a); left(b)
show(fig)
