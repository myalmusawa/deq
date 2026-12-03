# Section 8.6: the quarter car with its wheel (data source: body 300 kg, wheel
# 30 kg, k = 20000, c = 1500, tyre 160000 N/m). Transform both equations from
# rest, solve the 2 x 2 system by Cramer's rule, and read Delta(s) and its roots.
import numpy as np
from scipy import signal

m1, m2, k, c, kt = 300.0, 30.0, 20000.0, 1500.0, 160000.0
P1, P2, Q = [m1, c, k], [m2, c, k + kt], [c, k]
Delta = np.polysub(np.polymul(P1, P2), np.polymul(Q, Q))   # determinant
print("Delta(s) coefficients:", Delta)
for r in np.roots(Delta)[::2]:
    print(f"  roots {r.real:.2f} +- {abs(r.imag):.2f}i: "
          f"{abs(r) / (2 * np.pi):.2f} Hz, zeta = {-r.real / abs(r):.2f}")
body = signal.lti(np.polymul([kt], Q), Delta)    # X1 = kt (cs + k) Y / Delta
wheel = signal.lti(np.polymul([kt], P1), Delta)  # X2 = kt P1(s) Y / Delta
t = np.arange(0, 3, 0.0001)
eps = 0.5 / (60 / 3.6)                           # the pothole of Example 8.5.3
y = np.where(t < eps, -0.04, 0.0)
x1, x2 = signal.lsim(body, y, t)[1], signal.lsim(wheel, y, t)[1]
push = kt * (y - x2)                             # change in the tyre's push
print(f"pothole at 60 km/h: body down {-1000 * x1.min():.1f} mm, wheel down "
      f"{-1000 * x2.min():.1f} mm")
print(f"the tyre's push changes from {push.min():.0f} to {push.max():.0f} N; "
      f"static load {(m1 + m2) * 9.81:.0f} N")
