# Figure 7.3.1 (b) -- the current in a series RLC circuit tuned to 999 kHz
# (L = 240 microhenry, illustrative), as a fraction of its largest value R/Z,
# against the frequency of the incoming signal, for R = 5, 13.6 and 30 ohms.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
L, f0 = 240e-6, 999e3
C = 1 / ((2 * np.pi * f0)**2 * L)
f = np.linspace(960e3, 1038e3, 781)
cols = [f / 1e3]
for R in (5.0, 13.6, 30.0):
    Z = np.hypot(R, 2 * np.pi * f * L - 1 / (2 * np.pi * f * C))
    cols.append(R / Z)
    half = f[R / Z >= 1 / np.sqrt(2)]
    print(f"R = {R}: half-power band {half[0] / 1e3:.2f} to {half[-1] / 1e3:.2f} kHz")
np.savetxt(DATA / "rlc_response.csv", np.c_[cols].T, delimiter=",",
           header="f_kHz,R5,R13,R30", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("7.3.1", 1, 1, size=(6, 3.4))
for c, lab, col in zip(cols[1:], ("R = 5", "R = 13.6", "R = 30"),
                       (TANK, CAR, ORANGE)):
    ax.plot(cols[0], c, color=col, lw=1.4, label=lab)
for d in (-18, -9, 9, 18):
    ax.axvline(999 + d, color=GRAY, lw=0.6, ls=":")
ax.set(xlabel="frequency (kHz)", ylabel="current / largest current")
ax.legend(fontsize=8, frameon=False)
left(ax)
show(fig)
