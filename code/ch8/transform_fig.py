# Figure 8.1.1 -- what the transform adds up: (a) the integrand e^{-st} f(t) for
# f(t) = t and three values of s; the area under each curve is F(s) = 1/s^2;
# (b) F(s) = 1/s^2, with the three areas marked.
import numpy as np
from pathlib import Path
from scipy.integrate import quad

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
S = (0.5, 1.0, 2.0)
t = np.linspace(0, 12, 601)
cols = [t, t] + [t * np.exp(-s * t) for s in S]
np.savetxt(DATA / "integrands.csv", np.c_[tuple(cols)], delimiter=",",
           header="t,f,s05,s1,s2", comments="", fmt="%.5f")
for s in S:
    area = quad(lambda u: u * np.exp(-s * u), 0, np.inf)[0]
    print(f"s = {s}: area {area:.4f}, 1/s^2 = {1 / s**2:.4f}, "
          f"integrand peaks at t = 1/s = {1 / s:.1f}")
ss = np.linspace(0.35, 3, 300)
np.savetxt(DATA / "transform_t.csv", np.c_[ss, 1 / ss**2], delimiter=",",
           header="s,F", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("8.1.1", 1, 2, size=(9, 3.4))
a.plot(t, t, color=GRAY, ls="--", lw=0.8, label="f(t) = t")
for s, c in zip(S, (TEAL, ORANGE, CAR)):
    a.plot(t, t * np.exp(-s * t), color=c, lw=1.2, label=f"s = {s}")
a.set(xlim=(0, 12), ylim=(0, 1.0), xlabel="t", title="(a) e^{-st} t")
a.legend(fontsize=7)
b.plot(ss, 1 / ss**2, color=INK, lw=1.2)
b.plot(S, [1 / s**2 for s in S], "o", color=ORANGE)
b.set(xlim=(0, 3), ylim=(0, 8), xlabel="s", title="(b) F(s) = 1/s^2")
left(a); left(b)
show(fig)
