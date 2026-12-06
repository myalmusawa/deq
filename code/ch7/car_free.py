# Figure 7.1.1 and Section 7.1: free motion of the quarter car
# m x'' + c x' + k x = 0 with
# m = 300 kg, k = 20000 N/m, c = 1500 N s/m (values from vehicle-dynamics notes,
# see the data sources), released from x(0) = 0.075 m at rest (a hump's height).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
DATA.mkdir(parents=True, exist_ok=True)

m, k, c = 300.0, 20000.0, 1500.0
w0 = np.sqrt(k / m)
zeta = c / (2 * np.sqrt(m * k))
rho, wd = zeta * w0, w0 * np.sqrt(1 - zeta**2)
print(f"omega0 = {w0:.3f} rad/s ({w0 / (2 * np.pi):.2f} Hz), zeta = {zeta:.3f}, "
      f"critical c = {2 * np.sqrt(m * k):.0f} N s/m")
print(f"rho = {rho:.3f} 1/s, omega_d = {wd:.3f} rad/s, period {2 * np.pi / wd:.3f} s, "
      f"successive maxima ratio {np.exp(-rho * 2 * np.pi / wd):.4f}")
x0 = 0.075
A, B = x0, rho * x0 / wd                      # x = e^{-rho t}(A cos wd t + B sin wd t)
R, delta = np.hypot(A, B), np.arctan2(B, A)
print(f"x = {R:.4f} e^(-{rho:.3f} t) cos({wd:.3f} t - {delta:.4f})")
zeros = (delta + np.pi / 2 + np.pi * np.arange(4)) / wd
print("crossings of equilibrium at t =", np.round(zeros, 3))
t = np.linspace(0, 3, 3001)
x = np.exp(-rho * t) * (A * np.cos(wd * t) + B * np.sin(wd * t))
last = t[np.abs(x) >= 0.005][-1]
n_cross = int(np.sum(zeros < last))
print(f"inside +-5 mm for good after t = {last:.3f} s, "
      f"after {n_cross} crossing(s); envelope reaches 5 mm at "
      f"{np.log(R / 0.005) / rho:.3f} s")
np.savetxt(DATA / "car_free.csv", np.c_[t, x, R * np.exp(-rho * t)],
           delimiter=",", header="t,x,env", comments="", fmt="%.6f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("7.1.1", 1, 1, size=(5.5, 3.4))
a.plot(t, 1000 * x, color=CAR, lw=1.6)
a.plot(t, 1000 * R * np.exp(-rho * t), color=GRAY, ls="--", lw=1)
a.plot(t, -1000 * R * np.exp(-rho * t), color=GRAY, ls="--", lw=1)
a.axhspan(-5, 5, color=GRAY, alpha=0.2)
a.set(xlabel="t (s)", ylabel="x (mm)", xlim=(0, 2))
left(a)
show(fig)
