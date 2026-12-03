# Section 7.3: tuning a series RLC circuit across the medium-wave band
# (531-1602 kHz, stations every 9 kHz) with L = 240 microhenry (illustrative).
import numpy as np
from scipy.integrate import solve_ivp

L = 240e-6
C = lambda f: 1 / ((2 * np.pi * f)**2 * L)       # tunes the circuit to f
for f in (531e3, 999e3, 1602e3):
    print(f"station {f / 1e3:6.0f} kHz: C = {C(f) * 1e12:5.1f} pF")
f0 = 999e3
Z = lambda f, R: np.hypot(R, 2 * np.pi * f * L - 1 / (2 * np.pi * f * C(f0)))
for R in (5.0, 13.6, 30.0):                        # resistance in ohms
    print(f"R = {R:4.1f}: bandwidth {R / (2 * np.pi * L) / 1e3:5.2f} kHz, "
          f"Q = {2 * np.pi * f0 * L / R:5.1f}, neighbour 9 kHz away gets "
          f"{R / Z(f0 + 9e3, R):.2f} of the current")
# check with the circuit itself: t in microseconds, E = cos(2 pi f t)
R, f = 13.6, f0 + 9e3
def rhs(t, y):                                     # y = (q, i); 1 us = 1e-6 s
    E = np.cos(2 * np.pi * f * t * 1e-6)
    return [y[1] * 1e-6, (E - R * y[1] - y[0] / C(f0)) / L * 1e-6]
s = solve_ivp(rhs, (0, 400), [0, 0], max_step=0.02, rtol=1e-8, atol=1e-14)
amp = np.abs(s.y[1][s.t > 300]).max()
print(f"simulated current {amp:.4f} A, formula {1 / Z(f, R):.4f} A")
