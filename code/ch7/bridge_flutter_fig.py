# Figure 7.6.2 -- the self-excited model of the Tacoma bridge: the amplitude
# of the twist, 1 degree e^{(a1 - b) t / 2}, for three wind speeds
# (illustrative a1 and b, with fn = 0.2 Hz and zeta = 0.01).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
fn, zeta, Uc = 0.2, 0.01, 15.0
wn = 2 * np.pi * fn
b = 2 * zeta * wn
t = np.linspace(0, 600, 601)
cols = [t / 60]
for U in (10.0, 15.0, 42 * 0.44704):
    sigma = (b * (2 * U / Uc - 1) - b) / 2        # growth rate (a1 - b)/2
    cols.append(np.exp(sigma * t))
np.savetxt(DATA / "tacoma_growth.csv", np.c_[cols].T, delimiter=",",
           header="tmin,U10,U15,U19", comments="", fmt="%.5f")
print("self-excited model: amplitudes after 10 min",
      [f"{c[-1]:.3f}" for c in cols[1:]])

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("7.6.2", 1, 1, size=(5.5, 3.4))
for c, lab, col in zip(cols[1:], ("10 m/s", "15 m/s", "18.8 m/s"),
                       (TANK, GRAY, ORANGE)):
    a.plot(cols[0], c, color=col, lw=1.5, label=lab)
a.set(xlabel="t (min)", ylabel="amplitude (deg)")
a.legend(fontsize=8, frameon=False)
left(a)
show(fig)
