# Figure 7.5.1 -- the period of the pendulum (7.5.4) and of the hard spring
# x'' + 5x + 50x^3 = 0 (scaled car with a bump stop), as a fraction of the
# linear period, against the amplitude as a fraction of its largest value.
import numpy as np
from pathlib import Path
from scipy.integrate import quad
from scipy.special import ellipk

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
deg = np.linspace(0.5, 175, 350)
Tp = 2 * ellipk(np.sin(np.radians(deg) / 2)**2) / np.pi      # T / T0
A = np.linspace(0.001, 0.3, 300)
V = lambda x: 2.5 * x**2 + 12.5 * x**4
Th = [4 * quad(lambda x: 1 / np.sqrt(2 * (V(a) - V(x))), 0, a, limit=200)[0]
      for a in A]
Th = np.array(Th) / (2 * np.pi / np.sqrt(5))
print(f"hard spring: T/T0 = {Th[A.searchsorted(0.1)]:.4f} at A = 0.1, "
      f"{Th[-1]:.4f} at A = 0.3")
np.savetxt(DATA / "period_pendulum.csv", np.c_[deg / 175, Tp], delimiter=",",
           header="s,T", comments="", fmt="%.5f")
np.savetxt(DATA / "period_hard.csv", np.c_[A / 0.3, Th], delimiter=",",
           header="s,T", comments="", fmt="%.5f")
# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("7.5.1", 1, 1, size=(5.5, 3.4))
a.plot(deg / 175, Tp, color=TEAL, lw=1.5, label="pendulum (soft)")
a.plot(A / 0.3, Th, color=CAR, lw=1.5, label="hard spring")
a.axhline(1, color=GRAY, lw=0.6, ls=":")
a.set(xlabel="amplitude / largest amplitude", ylabel="T / T0")
a.legend(fontsize=8, frameon=False)
left(a)
show(fig)
