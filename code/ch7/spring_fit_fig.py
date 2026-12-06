# Figure 7.1.3 -- the Duke recording of a real spring (data/ch7/duke_spring.csv)
# and the damped oscillation (7.1.3) fitted to it by least squares.
import numpy as np
from pathlib import Path
from scipy.optimize import curve_fit

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
t, y = np.loadtxt(DATA / "duke_spring.csv", delimiter=",", skiprows=5).T
model = lambda t, e, R, rho, w, d: e + R * np.exp(-rho * t) * np.cos(w * t - d)
p, _ = curve_fit(model, t, y, p0=[0.71, 0.2, 0.2, 5.8, 0])
e, R, rho = p[:3]
print(f"fit: equilibrium {e:.4f} m, amplitude {R:.4f} m, rho = {rho:.4f}, "
      f"omega_d = {p[3]:.4f}")
np.savetxt(DATA / "spring_fit.csv", np.c_[t, y, model(t, *p)], delimiter=",",
           header="t,y,fit", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("7.1.3", 1, 1, size=(5.5, 3.4))
a.plot(t, y, ".", ms=2.5, color=GRAY, label="recording")
a.plot(t, model(t, *p), color=CAR, lw=1.2, label="fit")
a.set(xlabel="t (s)", ylabel="distance (m)", xlim=(0, 10))
a.legend(fontsize=8, frameon=False)
left(a)
show(fig)
