# Which damper calms the car fastest? For x'' + c x' + 5x = 0 with x(0) = 0.1,
# x'(0) = 0, find the time after which |x| stays below 5 mm, for many c.
import numpy as np
from scipy.integrate import solve_ivp

t = np.linspace(0, 20, 20001)                    # every millisecond

def settling_time(c, band=0.005):
    car = lambda t, u: [u[1], -5 * u[0] - c * u[1]]      # x' = v, v' = -5x - cv
    x = solve_ivp(car, (0, 20), [0.1, 0], t_eval=t, rtol=1e-10, atol=1e-13).y[0]
    outside = np.nonzero(abs(x) > band)[0]       # samples outside the band
    return t[outside[-1] + 1]

for c in (1, 2, 3, 4, 5, 6, 8):
    print(f"c = {c}: settled after {settling_time(c):.2f} s")

cs = np.linspace(2, 6, 201)
ts = [settling_time(c) for c in cs]
best = np.argmin(ts)
print(f"fastest: c = {cs[best]:.2f}, settled after {ts[best]:.2f} s")
jump = np.argmax(-np.diff(ts))                   # the largest drop between steps
print(f"largest drop: from {ts[jump]:.2f} s at c = {cs[jump]:.2f}"
      f" to {ts[jump + 1]:.2f} s at c = {cs[jump + 1]:.2f}")
cc = 2 * np.sqrt(5)                              # the least c with no overshoot
print(f"c = 2 sqrt(5) = {cc:.2f}: settled after {settling_time(cc):.2f} s")
