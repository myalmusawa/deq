# Chapter 5 opener -- one solution of the predator-prey system drawn twice: against time, and as a
# closed loop in the plane of the two stocks (illustrative values of Section 5.1, no fishing).
# Four moments are marked on both drawings, in time order: fewest predators, most prey,
# most predators, fewest prey.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)
a, b, c, d = 1.0, 0.002, 0.5, 0.0005


def f(t, u):
    x, y = u
    return [a * x - b * x * y, -c * y + d * x * y]


t = np.linspace(0, 13, 1301)
sol = solve_ivp(f, (0, 13), [800, 300], t_eval=t, rtol=1e-10, atol=1e-8)
x, y = sol.y
np.savetxt(DATA / "opener_cycle.csv", np.c_[t, x, y], delimiter=",", header="t,x,y",
           comments="", fmt="%.4f")
first = t <= 9.2                                  # one full cycle (period 9.16 years)
marks = sorted([np.argmin(np.where(first, y, 1e9)), np.argmax(np.where(first, x, -1)),
                np.argmax(np.where(first, y, -1)), np.argmin(np.where(first, x, 1e9))])
labels = ["أ", "ب", "ج", "د"]                      # the letters printed on the figure
anchors = ["north", "west", "south", "east"]      # where each letter sits from its point on the loop
with open(DATA / "opener_points.csv", "w", encoding="utf-8") as fh:
    fh.write("n,lab,anchor,t,x,y\n")
    for n, k in enumerate(marks):
        fh.write(f"{n + 1},{labels[n]},{anchors[n]},{t[k]:.2f},{x[k]:.1f},{y[k]:.1f}\n")
        print(f"{n + 1}: t = {t[k]:.2f} years, prey {x[k]:.0f} t, predators {y[k]:.0f} t")
