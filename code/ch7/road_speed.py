# Section 7.2: the quarter car (m, c, k from the data sources) on a road whose
# height is Y cos(2 pi s / L): how much does the body move at each speed?
import numpy as np
from scipy.integrate import solve_ivp

m, c, k = 300.0, 1500.0, 20000.0
w0, zeta = np.sqrt(k / m), c / (2 * np.sqrt(m * k))
L, Y = 20.0, 0.02                              # illustrative: waves 20 m, 2 cm
T = lambda r: np.sqrt((1 + (2 * zeta * r)**2)
                     / ((1 - r**2)**2 + (2 * zeta * r)**2))   # (7.2.5)
print(f"critical speed L f0 = {3.6 * L * w0 / (2 * np.pi):.1f} km/h")
for kmh in (30, 60, 87, 120, 150):
    w = 2 * np.pi * (kmh / 3.6) / L               # how often a wave passes
    def rhs(t, x):                                 # (7.2.4) with y = Y cos wt
        y, dy = Y * np.cos(w * t), -Y * w * np.sin(w * t)
        return [x[1], (c * (dy - x[1]) + k * (y - x[0])) / m]
    s = solve_ivp(rhs, (0, 30), [0, 0], max_step=0.01, rtol=1e-8)
    amp = np.abs(s.y[0][s.t > 20]).max()           # after the transient
    print(f"{kmh:4d} km/h: r = {w / w0:.2f}, body {1000 * amp:5.1f} mm, "
          f"formula {1000 * Y * T(w / w0):5.1f} mm")
