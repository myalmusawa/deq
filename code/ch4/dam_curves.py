# Figure 4.6.2 and the numbers of Section 4.6 (steps 4 and 5): the lake of Wadi Jazan dam from 1 June to 31 December
# with the measured monthly flows of the five full years 1954, 1959-1962 (data/ch4/wadi_jizan_flows_1953_1963.csv),
# and the mean year. Same model as the experiment code/ch4/dam_lake.py:
#   V' = F(t) - W - E  (no rise above Vmax: the excess spills),   V c' = -(F - E) c   (clean inflow).
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "ch4"
Vmax, V0, W, E = 38.8, 30.0, 0.020, 0.025      # 38.8: what the lake holds today (Saudipedia)
d = pd.read_csv(DATA / "wadi_jizan_flows_1953_1963.csv", comment="#")
d = d[d.year_total.notna()].set_index("year")
order = ["jun", "jul", "aug", "sep", "oct", "nov", "dec", "jan", "feb", "mar", "apr", "may"]
days = np.array([30, 31, 31, 30, 31, 30, 31, 31, 28, 31, 30, 31])
edge = np.concatenate([[0], np.cumsum(days)])


def rhs(t, y, flow):
    V, c = y
    m = min(np.searchsorted(edge, t, side="right") - 1, len(flow) - 1)
    F = flow[m] / days[m]
    dV = F - W - E
    if V >= Vmax and dV > 0:
        dV = 0.0
    return [dV, -(F - E) * c / V]


def solve(flow):
    T = edge[len(flow)]
    return solve_ivp(rhs, [0, T], [V0, 1.0], args=(flow,), max_step=0.1, dense_output=True)


t = np.linspace(0, 214, 429)                       # 1 June to 31 December
cols = {"t": t}
for year, row in d.iterrows():
    s = solve(row[order[:7]].to_numpy(float))
    V, c = s.sol(t)
    cols[f"V{year:.0f}"], cols[f"c{year:.0f}"] = V, c
    print(f"{year:.0f}: June-Dec inflow {row[order[:7]].sum():.1f}; 31 Jul V = {s.sol(61)[0]:.1f}, c = {s.sol(61)[1]:.2f};"
          f" 31 Aug V = {s.sol(92)[0]:.1f}, c = {s.sol(92)[1]:.2f}; 31 Dec c = {c[-1]:.2f}")
mean = d[order].mean().to_numpy()
s = solve(mean)
V, c = s.sol(t)
cols["Vmean"], cols["cmean"] = V, c
pd.DataFrame(cols).to_csv(DATA / "dam_year.csv", index=False, float_format="%.4f")

print("mean monthly flow Jun..May:", np.round(mean, 2), " total", round(mean.sum(), 2))
print("shares %:", np.round(100 * mean / mean.sum(), 1))
Fj, Fa = mean[1] / 31, mean[2] / 31
print(f"mean July {mean[1]:.2f} = {Fj:.3f}/day, mean August {mean[2]:.2f} = {Fa:.3f}/day")
for day in [30, 44, 61, 84, 92]:
    print(f"  mean year, day {day}: V = {s.sol(day)[0]:.2f}, c = {s.sol(day)[1]:.3f}")
Vj = V0 - (W + E) * 30
print(f"a dry month from 30: V {Vj:.2f}, c x{(V0 / Vj)**(E / (W + E)):.4f}, exponent {E / (W + E):.3f}")
V1, c1 = s.sol(30)                                  # 1 July, mean year
tf = (Vmax - V1) / (Fj - W - E)
print(f"July: fill from {V1:.2f} to {Vmax} in {tf:.1f} days; pure dilution ratio {V1 / Vmax:.3f}, c then {s.sol(30 + tf)[1]:.3f}")
tauJ, tauA = Vmax / (Fj - E), Vmax / (Fa - E)
c2 = s.sol(61)[1]
print(f"tau July {tauJ:.1f} d, tau August {tauA:.1f} d; c on 1 Aug {c2:.3f}; from there to 0.25: {tauA * np.log(c2 / 0.25):.1f} days")
print(f"mean residence Vmax/90 = {Vmax / 90:.2f} yr = {12 * Vmax / 90:.1f} months; plant {W * 365:.1f}/yr"
      f" = {100 * W * 365 / 90:.0f}% of 90; plant alone empties a full lake in {Vmax / W / 365:.1f} yr")
print("June-December inflow of each year:", {int(y): round(r[order[:7]].sum(), 1) for y, r in d.iterrows()},
      " mean", round(mean[:7].sum(), 1))
print(f"Aramco World 1974: 2,507,000,000 ft^3 = {2.507e9 * 0.0283168466 / 1e6:.1f} million m^3")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["dam_year.csv"])
