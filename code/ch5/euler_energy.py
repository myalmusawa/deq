# Euler, improved Euler and RK4 of Section 2.4, unchanged, on the car without a
# damper written as a system: x' = v, v' = -5x, x(0) = 0.1, v(0) = 0, for 20 s.
import numpy as np

def euler(f, t, y, h):
    return y + h * f(t, y)

def improved_euler(f, t, y, h):
    k1 = f(t, y)
    k2 = f(t + h, y + h * k1)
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

car = lambda t, u: np.array([u[1], -5 * u[0]])          # u = (x, v)
energy = lambda u: u[1]**2 / 2 + 5 * u[0]**2 / 2
u0 = np.array([0.1, 0.0])
exact = 0.1 * np.cos(np.sqrt(5) * 20)                   # x(20) from the formula
methods = [("Euler", euler, 0.0025), ("improved", improved_euler, 0.005),
           ("RK4", rk4, 0.01)]
print("h = 0.01 for all three:   E(20)/E(0)   error in x(20)")
for name, step, _ in methods:
    u = solve(step, car, 0, u0, 20, 0.01)
    print(f"  {name:9s} {energy(u) / energy(u0):15.9f} {u[0] - exact:+13.1e}")
print(f"theorem 5.4.1: (1 + 5 h^2)^2000 = {(1 + 5 * 0.01**2)**2000:.9f}")
print("8000 values of f each:   h    E(20)/E(0)   error in x(20)")
for name, step, h in methods:
    u = solve(step, car, 0, u0, 20, h)
    ratio = energy(u) / energy(u0)
    print(f"  {name:9s} {h:6.4f} {ratio:12.6f} {u[0] - exact:+10.1e}")
