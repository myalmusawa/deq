# Figure 7.5.2 -- the pendulum (L = 1 m) released at 150 degrees, solved
# numerically, and the linear model from the same start.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp
from scipy.special import ellipk

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
g = 9.81
t = np.linspace(0, 6, 601)
th0 = np.radians(150)
s = solve_ivp(lambda t, y: [y[1], -g * np.sin(y[0])], (0, 6), [th0, 0],
              t_eval=t, rtol=1e-10, atol=1e-12)
np.savetxt(DATA / "pendulum150.csv",
           np.c_[t, np.degrees(s.y[0]), 150 * np.cos(np.sqrt(g) * t)],
           delimiter=",", header="t,nonlin,lin", comments="", fmt="%.4f")
T150 = 4 * ellipk(np.sin(th0 / 2)**2) / np.sqrt(g)      # (7.5.4) with L = 1
print(f"150 degrees: period {T150:.3f} s, "
      f"linear model {2 * np.pi / np.sqrt(g):.3f} s")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b = figure("7.5.2", 1, 1, size=(5.5, 3.4))
b.plot(t, np.degrees(s.y[0]), color=TEAL, lw=1.5, label="sin(theta)")
b.plot(t, 150 * np.cos(np.sqrt(g) * t), color=GRAY, ls="--", lw=1,
       label="linear")
b.set(xlabel="t (s)", ylabel="theta (deg)")
b.legend(fontsize=8, frameon=False)
left(b)
show(fig)
