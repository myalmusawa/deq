# Figure 7.5.1 -- (a) the period of the pendulum (7.5.4) and of the hard spring
# x'' + 5x + 50x^3 = 0 (scaled car with a bump stop), as a fraction of the linear
# period, against the amplitude as a fraction of its largest value in the plot;
# (b) the pendulum (L = 1 m) released at 150 degrees, and the linear model.
import numpy as np
from pathlib import Path
from scipy.integrate import quad, solve_ivp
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
g = 9.81
t = np.linspace(0, 6, 601)
th0 = np.radians(150)
s = solve_ivp(lambda t, y: [y[1], -g * np.sin(y[0])], (0, 6), [th0, 0],
              t_eval=t, rtol=1e-10, atol=1e-12)
np.savetxt(DATA / "pendulum150.csv",
           np.c_[t, np.degrees(s.y[0]), 150 * np.cos(np.sqrt(g) * t)],
           delimiter=",", header="t,nonlin,lin", comments="", fmt="%.4f")
print(f"150 degrees: period {2 * ellipk(np.sin(th0 / 2)**2) / np.pi * 2 * np.pi / np.sqrt(g):.3f} s, "
      f"linear model {2 * np.pi / np.sqrt(g):.3f} s")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("7.5.1", 1, 2, size=(9, 3.4))
a.plot(deg / 175, Tp, color=TEAL, lw=1.5, label="pendulum (soft)")
a.plot(A / 0.3, Th, color=CAR, lw=1.5, label="hard spring")
a.axhline(1, color=GRAY, lw=0.6, ls=":")
a.set(xlabel="amplitude / largest amplitude", ylabel="T / T0")
a.legend(fontsize=8, frameon=False)
b.plot(t, np.degrees(s.y[0]), color=TEAL, lw=1.5, label="sin(theta)")
b.plot(t, 150 * np.cos(np.sqrt(g) * t), color=GRAY, ls="--", lw=1, label="linear")
b.set(xlabel="t (s)", ylabel="theta (deg)")
b.legend(fontsize=8, frameon=False)
left(a); left(b)
show(fig)
