# Chapter 9 opener (an original drawing from the formulas): four linear
# systems x' = A x and their trajectories: a saddle, a stable node, a stable
# spiral point and a centre. Each panel is the square [-1, 1]^2.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch9"
DATA.mkdir(parents=True, exist_ok=True)
systems = {"saddle": [[0, 1], [1, 0]], "node": [[-2, 1], [1, -2]],
           "spiral": [[-0.3, 1], [-1, -0.3]], "centre": [[1, -2], [1, -1]]}
ang = np.radians(np.arange(0, 360, 30) + 15)
for name, A in systems.items():
    A = np.array(A, float)
    if name == "centre":
        starts = [(s, 0) for s in (0.2, 0.4, 0.6)]
    elif name == "saddle":
        q = (0.95, 0.75, 0.5, 0.25)
        starts = ([(1, -a) for a in q] + [(-1, a) for a in q]
                  + [(a, -1) for a in q] + [(-a, 1) for a in q])
    elif name == "spiral":
        starts = [(0.95 * np.cos(a), 0.95 * np.sin(a)) for a in ang[::3]]
    else:
        starts = [(np.cos(a), np.sin(a)) for a in ang]
    cols = []
    for s0 in starts:
        s = solve_ivp(lambda t, z: A @ z, (0, 12), s0, rtol=1e-9, atol=1e-12,
                      t_eval=np.linspace(0, 12, 1201))
        ok = (np.abs(s.y[0]) <= 1.0) & (np.abs(s.y[1]) <= 1.0)
        cols += [np.where(ok, s.y[0], np.nan), np.where(ok, s.y[1], np.nan)]
    np.savetxt(DATA / f"opener_{name}.csv", np.column_stack(cols), delimiter=",",
               header=",".join(f"x{k},y{k}" for k in range(len(starts))),
               comments="", fmt="%.5f")
    print(name, "T =", np.trace(A), "D =", round(np.linalg.det(A), 3),
          "eigenvalues", np.round(np.linalg.eigvals(A), 3))
