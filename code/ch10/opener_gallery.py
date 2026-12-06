# Chapter 10 opener (an original drawing from the formulas): four nonlinear
# systems and their trajectories: the pendulum without friction, a prey with
# limited food and its predator, two competing species, and the van der Pol
# oscillator with its limit cycle.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch10"
DATA.mkdir(parents=True, exist_ok=True)
systems = {
    "pendulum": (lambda t, z: [z[1], -np.sin(z[0])], (-4, 4), (-2.6, 2.6),
                 [(0, s) for s in (0.5, 1.1, 1.6, 1.9999, -1.9999, 2.3, -2.3)]
                 + [(-2 * np.pi, s) for s in (0.8, 1.5)]
                 + [(2 * np.pi, s) for s in (0.8, 1.5)], 30),
    "limited": (lambda t, z: [z[0] * (1 - z[0] / 3) - 2 * z[0] * z[1],
                              -0.5 * z[1] + 0.5 * z[0] * z[1]], (0, 3.5), (0, 1),
                [(0.8, 0.3), (3.4, 0.95), (0.2, 0.95), (3.4, 0.06)], 60),
    "compete": (lambda t, z: [z[0] * (3 - z[0] - 2 * z[1]),
                              z[1] * (2 - z[0] - z[1])], (0, 3.2), (0, 3.2),
                [(0.05, s) for s in (0.3, 1.2, 2.4, 3.2)]
                + [(s, 0.05) for s in (0.6, 1.6, 3.2)]
                + [(3.2, s) for s in (1.2, 2.2)] + [(s, 3.2) for s in (1.5, 2.6)]
                + [(1.02, 1.0), (0.98, 1.0)], 30),
    "vdpol": (lambda t, z: [z[1], (1 - z[0] ** 2) * z[1] - z[0]], (-3, 3),
              (-3.5, 3.5), [(0.1, 0), (3, 3.5), (-3, -3.5), (-3, 2.5)], 30),
}
for name, (f, (x0, x1), (y0, y1), starts, T) in systems.items():
    cols = []
    for s0 in starts:
        s = solve_ivp(f, (0, T), s0, rtol=1e-9, atol=1e-11,
                      t_eval=np.linspace(0, T, 3001))
        ok = (s.y[0] >= x0) & (s.y[0] <= x1) & (s.y[1] >= y0) & (s.y[1] <= y1)
        cols += [np.where(ok, s.y[0], np.nan), np.where(ok, s.y[1], np.nan)]
    np.savetxt(DATA / f"opener_{name}.csv", np.column_stack(cols), delimiter=",",
               header=",".join(f"x{k},y{k}" for k in range(len(starts))),
               comments="", fmt="%.5f")
    print(name, len(starts), "trajectories")
