# Section 8.5: a numerical solver cannot take delta(t - a). Two ways around it,
# for x'' + 2x' + 5x = delta(t) + A delta(t - pi/2) from rest, A = e^{-pi/2}:
# stop at each blow and add I/m to the velocity, or push with 1/eps for eps s.
import numpy as np
from scipy.integrate import solve_ivp

rhs = lambda t, x: [x[1], -2 * x[1] - 5 * x[0]]
blows = [(0.0, 1.0), (np.pi / 2, np.exp(-np.pi / 2))]   # (time, impulse I), m = 1
g = lambda u: 0.5 * np.exp(-u) * np.sin(2 * u) * (u >= 0)
exact = lambda t: sum(I * g(t - a) for a, I in blows)

x, t0, ts, xs = np.array([0.0, 0.0]), 0.0, [], []
for a, I in blows + [(4.0, 0.0)]:
    if a > t0:                                   # free motion up to the blow
        s = solve_ivp(rhs, (t0, a), x, rtol=1e-10, atol=1e-12)
        ts += list(s.t); xs += list(s.y[0]); x = s.y[:, -1].copy()
    x[1] += I                                    # the blow: x' jumps by I/m
    t0 = a
ts, xs = np.array(ts), np.array(xs)
print(f"restart: largest error {np.abs(xs - exact(ts)).max():.1e}; after the"
      f" second blow |x| <= {np.abs(xs[ts > 1.6]).max():.1e}")

eps = 0.01                                       # the tall short push instead
f = lambda t: sum(I / eps * (a <= t < a + eps) for a, I in blows)
s = solve_ivp(lambda t, x: [x[1], f(t) - 2 * x[1] - 5 * x[0]], (0, 4),
              [0, 0], max_step=eps / 4, rtol=1e-8)
print(f"push of {eps} s: {len(s.t)} steps, largest error "
      f"{np.abs(s.y[0] - exact(s.t)).max():.1e}")
