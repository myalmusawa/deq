# Figure 8.4.1 -- the quarter car (m = 300, c = 1500, k = 20000) at 30 km/h over
# a row of the ministry's sinusoidal humps (75 mm, 4.3 m): (a) one every 50 m;
# (b) one every 6.4 m, the spacing that puts the first harmonic at resonance.
import numpy as np
from pathlib import Path
from scipy import signal

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
m, c, k = 300.0, 1500.0, 20000.0
h, ell, v = 0.075, 4.3, 30 / 3.6
tau = ell / v
car = signal.lti([c, k], [m, c, k])
out = {}
for name, L, T in (("far", 50.0, 14.0), ("near", 6.4, 6.0)):
    P = L / v
    t = np.arange(0, T, 0.002)
    y = sum(np.where((t >= j * P) & (t < j * P + tau),
                     h * np.sin(np.pi * (t - j * P) / tau), 0)
            for j in range(int(T / P) + 1))
    x = signal.lsim(car, y, t)[1]
    print(f"{name}: L = {L} m, a hump every {P:.3f} s; body between "
          f"{1000 * x.min():.0f} and {1000 * x.max():.0f} mm")
    np.savetxt(DATA / f"humps_{name}.csv", np.c_[t, 1000 * y, 1000 * x],
               delimiter=",", header="t,y,x", comments="", fmt="%.4f")
    out[name] = (t, y, x)

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("8.4.1", 1, 2, size=(9, 3.2))
for a, (name, title) in zip(ax, (("far", "(a) a hump every 50 m"),
                                 ("near", "(b) a hump every 6.4 m"))):
    t, y, x = out[name]
    a.plot(t, 1000 * y, color=GRAY, lw=0.9, label="road y (mm)")
    a.plot(t, 1000 * x, color=CAR, lw=1.2, label="body x (mm)")
    a.set(xlabel="t", title=title)
    left(a)
ax[0].legend(fontsize=7)
show(fig)
