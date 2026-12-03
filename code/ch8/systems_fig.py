# Figure 8.6.1 -- two systems solved by the transform.
# (a) two tanks of 1000 m^3 in series, F = 5 m^3/min, and R m^3/min pumped from
#     the second back to the first (illustrative values). The intake is 42
#     instead of 40 for one hour; U2 = H2(s) Cin(s) (Example 8.6.1).
# (b) the quarter car with its wheel over the pothole of Example 8.5.3 at
#     60 km/h: body x1 and wheel x2 (Example 8.6.3).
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

m1, m2, k, c, kt = 300.0, 30.0, 20000.0, 1500.0, 160000.0
P1, P2, Q = [m1, c, k], [m2, c, k + kt], [c, k]
D = np.polysub(np.polymul(P1, P2), np.polymul(Q, Q))
tb = np.arange(0, 1.5, 0.0005)
y = np.where(tb < 0.5 / (60 / 3.6), -0.04, 0.0)
x1 = signal.lsim(signal.lti(np.polymul([kt], Q), D), y, tb)[1]
x2 = signal.lsim(signal.lti(np.polymul([kt], P1), D), y, tb)[1]
print(f"pothole: body down {-1000 * x1.min():.1f} mm, "
      f"wheel {-1000 * x2.min():.1f}")
np.savetxt(DATA / "two_mass.csv", np.c_[tb, 1000 * y, 1000 * x1, 1000 * x2],
           delimiter=",", header="t,y,x1,x2", comments="", fmt="%.4f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("8.6.1", 1, 2, size=(9, 3.3))
labels = ("R = 0", "R = 5", "R = 20")
for u, n, col in zip(cols[1:4], labels, (TANK, TEAL, ORANGE)):
    a.plot(t, u, color=col, lw=1.2, label=n)
a.plot(t, one, color=GRAY, ls="--", lw=0.9, label="one tank, 2000 m^3")
a.set(xlabel="t (min)", ylabel="c2", title="(a) second tank, one hour of 42")
a.legend(fontsize=7)
b.plot(tb, 1000 * y, color=GRAY, lw=0.9, label="road")
b.plot(tb, 1000 * x2, color=ORANGE, lw=1.2, label="wheel")
b.plot(tb, 1000 * x1, color=CAR, lw=1.4, label="body")
b.set(xlabel="t", ylabel="mm", title="(b) pothole at 60 km/h")
b.legend(fontsize=7)
left(a); left(b)
show(fig)
