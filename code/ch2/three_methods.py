# Euler, improved Euler and fourth-order Runge-Kutta on the coffee problem
# T' = -0.09 (T - 24), T(0) = 88: the temperature after 7 minutes.
import numpy as np

def euler(f, t, y, h):
    return y + h * f(t, y)

def improved_euler(f, t, y, h):
    k1 = f(t, y)                          # slope at the start
    k2 = f(t + h, y + h * k1)             # slope at the end predicted by Euler
    return y + h * (k1 + k2) / 2

def rk4(f, t, y, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2)
    k4 = f(t + h, y + h * k3)
    return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6

def solve(step, f, t0, y0, t_end, h):
    t, y = t0, y0
    for _ in range(round((t_end - t0) / h)):
        y, t = step(f, t, y, h), t + h
    return y

f = lambda t, T: -0.09 * (T - 24)
exact = 24 + 64 * np.exp(-0.09 * 7)
print("error at t = 7 for h = 1, 0.5, 0.25, and the ratio of the first two:")
for name, step in [("Euler", euler), ("improved", improved_euler), ("RK4", rk4)]:
    err = [exact - solve(step, f, 0, 88.0, 7, h) for h in (1, 0.5, 0.25)]
    print(f"  {name:9s}" + "".join(f"{e:+11.2e}" for e in err)
          + f"   ratio {err[0] / err[1]:4.1f}")
print(f"one RK4 step with h = 7: T(7) ~ {solve(rk4, f, 0, 88.0, 7, 7):.3f}"
      f"  (exact {exact:.3f})")
