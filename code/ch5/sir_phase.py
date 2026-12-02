# Figure 5.2.3 and Example 5.2.5 -- trajectories of the SIR model in the (S, I)
# plane. Along each one I + S - (N/R0) ln S stays constant (Example 5.2.5), so
# the curve is known exactly: I = I0 + S0 - S + (N/R0) ln(S/S0).
import numpy as np
from pathlib import Path
from scipy.optimize import brentq

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

N, R0 = 10_000, 2.5                        # illustrative values of Figure 5.1.1
k = N / R0                                 # the threshold S = N/R0 = 4000
starts = [(9990, 10), (8000, 2000), (6000, 4000), (9000, 10), (7000, 10),
          (3500, 3000), (3000, 1000)]


def I_of(S, S0, I0):
    return I0 + S0 - S + k * np.log(S / S0)


cols, names = [], []
for S0, I0 in starts:
    Sinf = brentq(lambda S: I_of(S, S0, I0), 1e-6, min(S0, k))   # where I = 0
    S = np.linspace(Sinf, S0, 400)
    I = np.maximum(I_of(S, S0, I0), 0)
    peak = I_of(k, S0, I0) if S0 > k else I0
    print(f"start ({S0}, {I0}): peak I = {peak:.0f}; "
          f"never infected S_inf = {Sinf:.0f}")
    cols += [S, I]
    names += [f"S{S0}_{I0}", f"I{S0}_{I0}"]
np.savetxt(DATA / "sir_phase.csv", np.column_stack(cols), delimiter=",",
           header=",".join(names), comments="", fmt="%.3f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.2.3", size=(6.4, 4.2))
ax.plot([0, N], [N, 0], color=GRAY, lw=1)
ax.axvline(k, color=EPID, ls="--", lw=1.2)
for j, (S0, I0) in enumerate(starts):
    S, I = cols[2 * j], cols[2 * j + 1]
    ax.plot(S, I, color=EPID if S0 > k else TANK, lw=1.6)
    ax.plot(S0, I0, "o", color=INK, ms=3)
    ax.plot(S[0], 0, "o", mfc="white", mec=INK, ms=4)
ax.text(k + 60, 9300, "$S=N/R_0$", color=EPID, va="top")
ax.text(5300, 4900, "$S+I=N$", color=GRAY, rotation=-40)
ax.set(xlim=(0, 10_000), ylim=(0, 10_000), xlabel="susceptible $S$",
       ylabel="infected $I$")
left(ax)
show(fig)
