# Figure 2.2.2 -- solutions of the harvested fish model (illustrative values from
# Section 1.4): P' = 0.5 P (1 - P/1000) - 100.  Curves stop when the stock reaches 0.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
f = lambda t, P: [0.5 * P[0] * (1 - P[0] / 1000) - 100]
empty = lambda t, P: P[0]
empty.terminal = True

for P0 in (60, 160, 250, 270, 280, 350, 450, 600, 900, 1120):
    s = solve_ivp(f, [0, 25], [P0], events=empty, rtol=1e-10, atol=1e-10, dense_output=True)
    t = np.linspace(0, s.t[-1], 300)
    np.savetxt(DATA / f"fish_P{P0}.csv", np.c_[t, s.sol(t)[0]], delimiter=",",
               header="t,P", comments="", fmt="%.4f")
    if s.t_events[0].size:
        print(f"P(0) = {P0:4d}: the stock is gone after {s.t_events[0][0]:5.2f} years")
    else:
        print(f"P(0) = {P0:4d}: P(5) = {s.sol(5)[0]:6.1f}, P(10) = {s.sol(10)[0]:6.1f},"
              f" P(20) = {s.sol(20)[0]:6.1f}")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, [
        "fish_P1120.csv", "fish_P160.csv", "fish_P250.csv",
        "fish_P270.csv", "fish_P280.csv", "fish_P350.csv",
        "fish_P450.csv", "fish_P60.csv", "fish_P600.csv",
        "fish_P900.csv"])
