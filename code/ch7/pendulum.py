# Section 7.5: the period of the pendulum theta'' + (g/L) sin(theta) = 0, released
# from rest at theta0, three ways: the elliptic integral (7.5.4), the series
# T0 (1 + theta0^2/16), and solve_ivp (the time of the first return to rest).
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk

g, L = 9.81, 1.0
T0 = 2 * np.pi * np.sqrt(L / g)                 # the linear model's period
rhs = lambda t, y: [y[1], -g / L * np.sin(y[0])]
at_rest = lambda t, y: y[1]                    # event: angular velocity = 0
at_rest.direction = 1                           # ... at the far side, -theta0
print(f"T0 = {T0:.4f} s")
for deg in (10, 30, 60, 90, 120, 150, 170):
    th0 = np.radians(deg)
    T_ell = 4 * np.sqrt(L / g) * ellipk(np.sin(th0 / 2)**2)   # K(k), m = k^2
    s = solve_ivp(rhs, (0, 20), [th0, 0], events=at_rest,
                  rtol=1e-11, atol=1e-12)
    T_num = 2 * s.t_events[0][0]                # rest at -theta0 after T/2
    print(f"{deg:4d} deg: T/T0 elliptic {T_ell / T0:.5f}, "
          f"numerical {T_num / T0:.5f}, series {1 + th0**2 / 16:.5f}")
