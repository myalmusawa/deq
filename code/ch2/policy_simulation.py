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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.6.2", size=(6.4, 3.9))
for name, colour in (("q125", EPID), ("q100", "0.45"), ("e025", ORANGE)):
    d = read(DATA / f"policy_{name}.csv")
    keep = d["t"] <= 40
    ax.plot(d["t"][keep], d["P"][keep], color=colour, lw=2.2)
box = dict(fc="white", ec="none", pad=1)
ax.text(8.4, 90, "quota 125", color=EPID, va="center", bbox=box)
ax.text(30, 505, "quota 100: on the edge", color="0.35", ha="center", va="bottom", bbox=box)
ax.text(30, 368, "effort 0.25", color=ORANGE, ha="center", va="top", bbox=box)
ax.set(xlim=(0, 40), ylim=(0, 560), xticks=range(0, 41, 10), yticks=[0, 125, 250, 375, 500],
       xlabel="time $t$ (years)", ylabel="stock $P$ (tonnes)")
left(ax)
show(fig)
