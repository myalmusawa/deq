# How long does each half of a tank take to drain?
# Torricelli: A(h) dh/dt = -c a sqrt(2 g h). With units in which c a sqrt(2g) = 1,
# the time to fall from H to h is the integral of A(s)/sqrt(s) from h to H.
import numpy as np
from scipy.integrate import quad

shapes = {"cylinder":       (lambda h: 1.0,          1.0),  # surface area, height
          "cone, tip down": (lambda h: h**2,         1.0),
          "water clock":    (lambda h: np.sqrt(h),   1.0),
          "sphere":         (lambda h: 2 * h - h**2, 2.0)}  # radius 1
for name, (A, H) in shapes.items():
    f = lambda h: A(h) / np.sqrt(h)
    total = quad(f, 0, H)[0]
    top = quad(f, H / 2, H)[0]
    print(f"{name:15s} total {total:6.3f}   top half {top:6.3f}"
          f"   top half / total = {top / total:.3f}")
