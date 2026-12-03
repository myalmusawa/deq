# Section 6.6: the car x'' + 2x' + 5x = f(t) from rest on an irregular road. Its
# response is the convolution of f with the impulse response g = exp(-t)sin(2t)/2.
import numpy as np
from scipy.integrate import solve_ivp

dt = 0.001
t = np.arange(0, 10 + dt / 2, dt)
g = 0.5 * np.exp(-t) * np.sin(2 * t)                # impulse response (6.6.1)
knots = np.arange(0, 10.5, 0.5)                     # a push every half second
f = np.interp(t, knots, np.random.default_rng(6).normal(0, 1, knots.size))
x_conv = np.convolve(g, f)[: t.size] * dt           # sum of g(t - s) f(s) ds
rhs = lambda s, x: [x[1], np.interp(s, t, f) - 2 * x[1] - 5 * x[0]]
sol = solve_ivp(rhs, (0, 10), [0, 0], t_eval=t, max_step=0.01,
                rtol=1e-10, atol=1e-12)
for k in (2000, 5000, 9000):
    print(f"t = {t[k]:.0f}: convolution {x_conv[k]:+.5f},"
          f" solve_ivp {sol.y[0, k]:+.5f}")
print(f"largest difference: {np.abs(x_conv - sol.y[0]).max():.1e}")
