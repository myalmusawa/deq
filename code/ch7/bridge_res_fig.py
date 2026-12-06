# Figure 7.6.1 -- the resonance model of the Tacoma bridge (vortex shedding at
# S U / D): the amplification G against the wind speed, with zeta = 0.01
# (illustrative).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
D, S, fn, zeta = 8 * 0.3048, 0.11, 0.2, 0.01
U = np.linspace(0.2, 25, 500)
r = S * U / D / fn
G = 1 / np.sqrt((1 - r**2)**2 + (2 * zeta * r)**2)
np.savetxt(DATA / "tacoma_resonance.csv", np.c_[U, G], delimiter=",",
           header="U,G", comments="", fmt="%.5f")
print(f"resonance model: G peak {G.max():.1f} at U = {U[G.argmax()]:.1f} m/s; "
      f"G at 18.8 m/s = {np.interp(18.8, U, G):.3f}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("7.6.1", 1, 1, size=(5.5, 3.4))
a.semilogy(U, G, color=CAR, lw=1.5)
a.axvline(18.8, color=GRAY, ls=":")
a.set(xlabel="wind speed (m/s)", ylabel="G")
left(a)
show(fig)
