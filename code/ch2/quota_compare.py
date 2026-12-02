# Figure 2.3.1 -- the harvested stock P' = 0.5 P (1 - P/1000) - h (illustrative values from
# Section 1.4), starting from the equilibrium 723.6 reached under the old quota h = 100.
# With h = 120 the stock settles at 600; with h = 130 it lingers near 500 and then collapses.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
empty = lambda t, P: P[0]
empty.terminal = True

for h in (120, 130):
    f = lambda t, P: [0.5 * P[0] * (1 - P[0] / 1000) - h]
    s = solve_ivp(f, [0, 60], [723.6], events=empty, rtol=1e-10, atol=1e-10, dense_output=True)
    t = np.linspace(0, s.t[-1], 400)
    np.savetxt(DATA / f"quota_{h}.csv", np.c_[t, s.sol(t)[0]], delimiter=",",
               header="t,P", comments="", fmt="%.4f")
    years = [y for y in (10, 20, 30, 40, 45) if y < s.t[-1]]
    print(f"h = {h}: " + ", ".join(f"P({y}) = {s.sol(y)[0]:.0f}" for y in years))
    if s.t_events[0].size:
        print(f"         the stock is gone after {s.t_events[0][0]:.1f} years")

# time spent between 600 and 400 tonnes when h = 130, from v' = -5 - 0.0005 v^2, v = P - 500
a, d = 0.0005, 5.0
print(f"bottleneck 600 -> 400: {2 / np.sqrt(a * d) * np.arctan(100 * np.sqrt(a / d)):.1f} years")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("2.3.1", size=(6.4, 4))
ax.axhspan(400, 600, color="#E7E4D8", alpha=0.7, lw=0)
ax.axhline(600, color="0.6", ls="--", lw=1.4)
ax.axhline(500, color=TEAL, ls=":", lw=1.4)
for h, colour in ((120, FISH), (130, EPID)):
    d = read(DATA / f"quota_{h}.csv")
    ax.plot(d["t"], d["P"], color=colour, lw=2.2)
box = dict(fc="white", ec="none", pad=1)
ax.text(44, 612, "$h=120$", color=FISH, ha="center", va="bottom", bbox=box)
ax.text(44.5, 250, "$h=130$", color=EPID, ha="right", va="center", bbox=box)
ax.text(55.5, 500, "where the equilibrium was", color=TEAL, fontsize=8, va="center")
ax.set(xlim=(0, 55), ylim=(0, 800), xticks=range(0, 51, 10), yticks=[0, 200, 400, 500, 600, 724],
       xlabel="time $t$ (years)", ylabel="stock $P$ (tonnes)")
left(ax)
show(fig)
