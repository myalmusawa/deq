# Figure 7.1.2 -- the quarter car of Section 7.1 (m = 300 kg, k = 20000 N/m)
# released from x(0) = 0.075 m at rest, with dampers that give zeta = 0.1,
# 0.31 (the source's c = 1500 N s/m), 1 and 2.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
DATA.mkdir(parents=True, exist_ok=True)

m, k, x0 = 300.0, 20000.0, 0.075
w0 = np.sqrt(k / m)
t = np.linspace(0, 3, 3001)
cols = [t]
for z in (0.1, c_src := 1500 / (2 * np.sqrt(m * k)), 1.0, 2.0):
    cz = 2 * z * np.sqrt(m * k)
    r = np.roots([m, cz, k])
    if z < 1:
        a, b = -r[0].real, abs(r[0].imag)
        cols.append(x0 * np.exp(-a * t) * (np.cos(b * t) + a / b * np.sin(b * t)))
    elif z == 1:
        cols.append(x0 * (1 + w0 * t) * np.exp(-w0 * t))
    else:
        r1, r2 = sorted(r.real)[::-1]          # r2 < r1 < 0
        cols.append(x0 * (-r2 * np.exp(r1 * t) + r1 * np.exp(r2 * t)) / (r1 - r2))
    x = cols[-1]
    print(f"zeta = {z:.2f}: c = {cz:.0f} N s/m, roots {np.round(r, 2)}, "
          f"lowest x = {1000 * x.min():.1f} mm")
np.savetxt(DATA / "car_dampers.csv", np.c_[tuple(cols)], delimiter=",",
           header="t,z01,z031,z1,z2", comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b = figure("7.1.2", 1, 1, size=(5.5, 3.4))
for col, lab, cl in zip(cols[1:], ("zeta = 0.1", "zeta = 0.31", "zeta = 1",
                                   "zeta = 2"), (ORANGE, CAR, TANK, GRAY)):
    b.plot(t, 1000 * col, color=cl, lw=1.4, label=lab)
b.set(xlabel="t (s)", ylabel="x (mm)", xlim=(0, 3))
b.legend(fontsize=8, frameon=False)
left(b)
show(fig)
