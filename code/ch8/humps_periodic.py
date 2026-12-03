# Section 8.4: the quarter car (m, c, k of the data source) over speed humps of
# the ministry's sinusoidal profile (75 mm, 4.3 m) at 30 km/h, one every L m.
# One hump gives x1; a row of humps gives the sum of delayed copies of x1, and
# the steady periodic motion x_ss(theta) = x1(theta) + x1(theta + P) + ...
import numpy as np
from scipy import signal

m, c, k = 300.0, 1500.0, 20000.0
h, ell, v = 0.075, 4.3, 30 / 3.6
tau = ell / v                                     # time on one hump
car = signal.lti([c, k], [m, c, k])               # X = (cs + k)/(ms^2+cs+k) Y
t = np.arange(0, 20, 0.001)
y1 = np.where(t < tau, h * np.sin(np.pi * t / tau), 0.0)
x1 = signal.lsim(car, y1, t)[1]                   # response to one hump
print(f"one hump: {tau:.3f} s on it, body up {x1.max():.4f} m, "
      f"down {x1.min():.4f} m")
for L in (50.0, 6.4):
    P = L / v
    th = np.arange(0, P, 0.001)
    xss = sum(np.interp(th + j * P, t, x1, right=0) for j in range(40))
    y = sum(np.where((t >= j * P) & (t < j * P + tau),
                     h * np.sin(np.pi * (t - j * P) / tau), 0)
            for j in range(int(20 / P) + 1))
    x = signal.lsim(car, y, t)[1]                 # the whole row at once
    late = (t > 20 - P)
    print(f"L = {L:4.1f} m, P = {P:.3f} s: steady motion from the sum "
          f"{xss.min():+.4f} to {xss.max():+.4f}; simulated "
          f"{x[late].min():+.4f} to {x[late].max():+.4f}")
print(f"what is left of a hump after 6 s: {np.exp(-c / (2 * m) * 6):.1e}")
