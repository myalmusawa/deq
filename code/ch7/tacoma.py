# Section 7.6: two models of the Tacoma Narrows torsional motion on 7 Nov 1940.
# Observed: wind about 42 mph, torsion at about 0.2 Hz; girders 8 ft deep
# (see the data sources). Strouhal number 0.11 as in the source; damping and
# the wind's coefficient a1(U) are illustrative.
import numpy as np
from scipy.integrate import solve_ivp

U, D, S, fn = 42 * 0.44704, 8 * 0.3048, 0.11, 0.2   # m/s, m, -, Hz
wn, zeta = 2 * np.pi * fn, 0.01
fs = S * U / D                                     # vortex-shedding frequency
r = fs / fn
G = 1 / np.sqrt((1 - r**2)**2 + (2 * zeta * r)**2)
print(f"resonance: shedding {fs:.2f} Hz, r = {r:.2f}, G = {G:.3f}; "
      f"resonance needs U = {fn * D / S:.1f} m/s")
b, Uc = 2 * zeta * wn, 15.0                        # illustrative flutter speed
a1 = lambda U: b * (2 * U / Uc - 1)                # wind's damping coefficient
for Ui in (10.0, 15.0, U):
    rhs = lambda t, y: [y[1], -(b - a1(Ui)) * y[1] - wn**2 * y[0]]
    s = solve_ivp(rhs, (0, 600), [np.radians(1), 0], max_step=0.05,
                  rtol=1e-9, atol=1e-12)
    late = np.abs(s.y[0][s.t > 590]).max()
    print(f"self-excited: U = {Ui:4.1f} m/s, damping {b - a1(Ui):+.4f}, "
          f"amplitude after 10 min {np.degrees(late):6.2f} deg")
up = s.t[1:][(s.y[0][:-1] < 0) & (s.y[0][1:] >= 0)]   # upward zero crossings
print(f"self-excited: at 42 mph the deck twists at "
      f"{1 / np.diff(up).mean():.3f} Hz, its own frequency")
