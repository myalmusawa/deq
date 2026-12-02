# Step 7 of the case study: does spraying prevent the outbreak, or delay it?
# The compartment model of Section 5.1 (a town of 10000, gamma = 0.2 per day,
# R0 = 2.5); spraying multiplies beta by (1 - p) from day 0 until day `stop`.
import numpy as np
from scipy.integrate import solve_ivp

N, g, b = 10000, 0.2, 5e-5

def town(p, stop):
    def f(t, u):
        bt = b * (1 - p) if t < stop else b      # beta while spraying, and after
        S, I = u
        return [-bt * S * I, bt * S * I - g * I]
    t = np.linspace(0, 365, 3651)                # one year, every 0.1 day
    s = solve_ivp(f, (0, 365), [9990, 10], t_eval=t, max_step=0.5,
                  rtol=1e-9, atol=1e-8)
    S, I = s.y
    return t[I.argmax()], I.max(), N - S[-1]     # peak day, peak, ever infected

print("spraying for good\n     p  peak day    peak  infected in a year")
for p in (0, 0.2, 0.4, 0.5, 0.55, 0.6, 0.65, 0.8):
    day, peak, ill = town(p, np.inf)
    print(f"{p:6.2f}{day:10.1f}{peak:8.0f}{ill:20.0f}")
print("spraying with p = 0.8 until day stop")
print("  stop  peak day    peak  infected in a year")
for stop in (30, 60, 90, 120):
    day, peak, ill = town(0.8, stop)
    print(f"{stop:6d}{day:10.1f}{peak:8.0f}{ill:20.0f}")
