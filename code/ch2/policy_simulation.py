# Figure 2.6.2 -- simulation (not data): the true growth rate is r = 0.4, lower than
# the r = 0.5 the managers assumed.  Stock under a quota of 125, a quota of 100, and
# an effort of 0.25, all starting from 500 tonnes, the stock that would give the
# maximum sustainable yield 125 if r were 0.5.  K = 1000 (illustrative).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
r, K = 0.4, 1000.0
policies = {"q125": lambda P: 125.0, "q100": lambda P: 100.0, "e025": lambda P: 0.25 * P}
empty = lambda t, P: P[0]
empty.terminal = True
for name, catch in policies.items():
    s = solve_ivp(lambda t, P: [r * P[0] * (1 - P[0] / K) - catch(P[0])], [0, 60], [500.0],
                  events=empty, rtol=1e-10, atol=1e-10, dense_output=True)
    t = np.linspace(0, s.t[-1], 300)
    np.savetxt(DATA / f"policy_{name}.csv", np.c_[t, s.sol(t)[0]], delimiter=",",
               header="t,P", comments="", fmt="%.4f")
    end = f"gone after {s.t_events[0][0]:.1f} years" if s.t_events[0].size else \
          f"P(60) = {s.sol(60)[0]:.0f}"
    print(f"{name}: P(10) = {s.sol(10)[0]:.0f}, {end}")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["policy_e025.csv", "policy_q100.csv", "policy_q125.csv"])
