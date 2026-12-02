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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("4.6.2", 1, 2, size=(9.6, 3.8))
L, R = ax
d = read(DATA / "dam_year.csv")
L.axhline(38.8, color="0.75", ls="--", lw=1)
R.axhspan(0, 0.25, color=GREEN, alpha=0.12, lw=0)
R.axhline(0.25, color=GREEN, ls="--", lw=1)
for a, v in ((L, "V"), (R, "c")):
    for year in (1959, 1960, 1962):
        a.plot(d["t"], d[f"{v}{year}"], color=TANK, alpha=0.35, lw=1.6)
    for year in (1954, 1961):
        a.plot(d["t"], d[f"{v}{year}"], color=TANK, lw=1.9)
    a.plot(d["t"], d[f"{v}mean"], color=INK, ls="--", lw=1.8)
    a.set_xlim(0, 214)
    a.set_xticks([0, 61, 122, 183], ["June", "August", "October", "December"], fontsize=8)
    left(a)
L.text(180, 39.0, "full", color="0.4", fontsize=8, ha="center", va="bottom")
L.set(ylim=(20, 42), yticks=[20, 25, 30, 35, 38.8], ylabel="$V$")
for y, text, colour, alpha in ((0.43, "1962", TANK, 0.6), (0.37, "1960", TANK, 0.6), (0.31, "1959", TANK, 0.6),
                               (0.18, "mean", INK, 1), (0.095, "1961", TANK, 1), (0.025, "1954", TANK, 1)):
    R.text(215, y, text, color=colour, alpha=alpha, fontsize=8, va="center")
R.text(4, 0.03, "safe limit (assumed)", color=GREEN, fontsize=8, va="bottom")
R.set(ylim=(0, 1.1), yticks=[0, 0.25, 0.5, 0.75, 1], ylabel="$c/c_0$")
show(fig)
