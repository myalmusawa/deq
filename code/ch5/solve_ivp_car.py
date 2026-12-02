# The worn damper, x'' + 2x' + 5x = 0, x(0) = 0.1, x'(0) = 0, with solve_ivp:
# the system, the options, and what comes back.
import numpy as np
from scipy.integrate import solve_ivp

def car(t, u):                      # t first, even when f does not use it
    x, v = u                        # the state u = [x, v]
    return [v, -5 * x - 2 * v]

def passes(t, u):                   # an event: x = 0, the body passes its rest
    return u[0]                     # position; solve_ivp finds where this is 0

t = np.linspace(0, 8, 801)          # where we want the solution
sol = solve_ivp(car, (0, 8), [0.1, 0], t_eval=t, events=passes,
                rtol=1e-8, atol=1e-10)
print(sol.message)
x, v = sol.y                        # one row for each unknown
exact = np.exp(-t) * (0.1 * np.cos(2 * t) + 0.05 * np.sin(2 * t))
print(f"{len(sol.t)} values asked for; f computed {sol.nfev} times")
print(f"largest error in x on [0, 8]: {abs(x - exact).max():.1e}")
print("x = 0 at t =", np.round(sol.t_events[0], 5))
zeros = (np.pi - np.arctan(2)) / 2 + np.pi / 2 * np.arange(5)
print("formula:      ", np.round(zeros, 5))

d = solve_ivp(car, (0, 8), [0.1, 0], dense_output=True)   # default tolerances
h = np.diff(d.t)                    # the step lengths it chose
print(f"defaults: {len(h)} steps from {h.min():.3f} to {h.max():.3f} s;"
      f" f computed {d.nfev} times")
print(f"largest error in x: {abs(d.sol(t)[0] - exact).max():.1e}")
