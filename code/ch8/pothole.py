# Section 8.5 (Example 8.5.3): the quarter car (m, c, k of the data source)
# over a pothole 0.5 m long and 4 cm deep (illustrative), at three speeds.
# Exact: the road is -d [1 - U(t - eps)]. Impulse: x = A h_y(t), A = -d eps.
import numpy as np
from scipy import signal

m, c, k = 300.0, 1500.0, 20000.0
ell, d = 0.5, 0.04
car = signal.lti([c, k], [m, c, k])               # H(s) = (cs + k)/(ms^2+cs+k)
t = np.arange(0, 4, 0.0002)
hy = signal.impulse(car, T=t)[1]                  # h_y, the response to delta
for kmh in (30, 60, 90):
    eps = ell / (kmh / 3.6)                       # time in the pothole
    x = signal.lsim(car, np.where(t < eps, -d, 0.0), t)[1]
    xa = -d * eps * hy
    out = t > eps
    print(f"{kmh} km/h: {eps:.3f} s in the pothole; body down "
          f"{-1000 * x.min():.1f} mm, impulse model {-1000 * xa[out].min():.1f}"
          f" mm; largest gap after it {1000 * np.abs(x - xa)[out].max():.2f} mm")
