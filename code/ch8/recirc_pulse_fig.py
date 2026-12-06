# Figure 8.6.1 -- two tanks of 1000 m^3 in series, F = 5 m^3/min, and R m^3/min
# pumped from the second back to the first (illustrative values). The intake
# is 42 instead of 40 for one hour; U2 = H2(s) Cin(s) (Example 8.6.1).
import numpy as np
from pathlib import Path
from scipy import signal

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
V1 = V2 = 1000.0
F = 5.0
t = np.arange(0, 1200.5, 0.5)
pulse = 2.0 * (t < 60)
cols, names = [t], ["t"]
for R in (0.0, 5.0, 20.0):
    a, b, q = (F + R) / V1, R / V1, (F + R) / V2
    Delta = np.polysub(np.polymul([1, a], [1, q]), [b * q])
    H2 = signal.lti([F / V1 * q], Delta)
    u2 = signal.lsim(H2, pulse, t)[1]
    roots = np.roots(Delta)
    print(f"R = {R:4.1f}: Delta = s^2 + {Delta[1]:.4f} s + {Delta[2]:.6f}; "
          f"time constants {', '.join(f'{-1 / r.real:.0f}' for r in roots)}"
          f" min; tank 2 peaks at {40 + u2.max():.3f} (t = {t[u2.argmax()]:.0f})")
    cols.append(40 + u2); names.append(f"R{int(R)}")
one = 40 + (2 * (1 - np.exp(-np.minimum(t, 60) / 400))        # one big tank
            * np.exp(-np.maximum(t - 60, 0) / 400))
print(f"one tank of 2000 m^3: peaks at {one.max():.3f}")
cols.append(one); names.append("one")
np.savetxt(DATA / "tanks_recirc.csv", np.c_[tuple(cols)], delimiter=",",
           header=",".join(names), comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("8.6.1", 1, 1, size=(5.5, 3.3))
labels = ("R = 0", "R = 5", "R = 20")
for u, n, col in zip(cols[1:4], labels, (TANK, TEAL, ORANGE)):
    a.plot(t, u, color=col, lw=1.2, label=n)
a.plot(t, one, color=GRAY, ls="--", lw=0.9, label="one tank, 2000 m^3")
a.set(xlabel="t (min)", ylabel="c2")
a.legend(fontsize=7)
left(a)
show(fig)
