# Figure 7.6.1 -- (b) the self-excited model: the amplitude of the twist,
# 1 degree e^{(a1 - b) t / 2}, for three wind speeds (illustrative a1, b);
# (a) the resonance model (vortex shedding at S U / D): the amplification
# G against the wind speed, with zeta = 0.01 (illustrative).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
D, S, fn, zeta, Uc = 8 * 0.3048, 0.11, 0.2, 0.01, 15.0
wn = 2 * np.pi * fn
b = 2 * zeta * wn
t = np.linspace(0, 600, 601)
cols = [t / 60]
for U in (10.0, 15.0, 42 * 0.44704):
    sigma = (b * (2 * U / Uc - 1) - b) / 2        # growth rate (a1 - b)/2
    cols.append(np.exp(sigma * t))
np.savetxt(DATA / "tacoma_growth.csv", np.c_[cols].T, delimiter=",",
           header="tmin,U10,U15,U19", comments="", fmt="%.5f")
U = np.linspace(0.2, 25, 500)
r = S * U / D / fn
G = 1 / np.sqrt((1 - r**2)**2 + (2 * zeta * r)**2)
np.savetxt(DATA / "tacoma_resonance.csv", np.c_[U, G], delimiter=",",
           header="U,G", comments="", fmt="%.5f")
print(f"resonance model: G peak {G.max():.1f} at U = {U[G.argmax()]:.1f} m/s; "
      f"G at 18.8 m/s = {np.interp(18.8, U, G):.3f}")
print("self-excited model: amplitudes after 10 min", [f"{c[-1]:.3f}" for c in cols[1:]])

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b2) = figure("7.6.1", 1, 2, size=(9, 3.4))
for c, lab, col in zip(cols[1:], ("10 m/s", "15 m/s", "18.8 m/s"),
                       (TANK, GRAY, ORANGE)):
    a.plot(cols[0], c, color=col, lw=1.5, label=lab)
a.set(xlabel="t (min)", ylabel="amplitude (deg)")
a.legend(fontsize=8, frameon=False)
b2.semilogy(U, G, color=CAR, lw=1.5)
b2.axvline(18.8, color=GRAY, ls=":")
b2.set(xlabel="wind speed (m/s)", ylabel="G")
left(a); left(b2)
show(fig)
