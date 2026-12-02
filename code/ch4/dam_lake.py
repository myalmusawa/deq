# A pollutant spilled into the lake of Wadi Jazan dam on 1 June: when is it safe?
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

Vmax, V0 = 38.8, 30.0       # million m^3: storage today (silt); 1 June (assumed)
W, E = 0.020, 0.025         # million m^3/day: water plant; evaporation (assumed)
DATA = Path(__file__).resolve().parents[2] / "data"   # the book's data folder
d = pd.read_csv(DATA / "ch4/wadi_jizan_flows_1953_1963.csv", comment="#")
d = d[d.year_total.notna()].set_index("year")         # the five full years
order = ["jun", "jul", "aug", "sep", "oct", "nov", "dec",
         "jan", "feb", "mar", "apr", "may"]           # a year from 1 June
days = np.array([30, 31, 31, 30, 31, 30, 31, 31, 28, 31, 30, 31])
edge = np.concatenate([[0], np.cumsum(days)])


def rhs(t, y, flow):        # flow: million m^3 in each month from June
    V, c = y
    m = min(np.searchsorted(edge, t, side="right") - 1, len(flow) - 1)
    F = flow[m] / days[m]
    dV = F - W - E
    if V >= Vmax and dV > 0:                  # full: the excess spills
        dV = 0.0
    return [dV, -(F - E) * c / V]             # V c' = -(F - E) c


def run(flow):              # first safe day (or None) and smallest c/c0
    T = edge[len(flow)]
    s = solve_ivp(rhs, [0, T], [V0, 1.0], args=(flow,), max_step=0.1,
                  dense_output=True)
    t = np.linspace(0, T, 10 * T + 1)
    c = s.sol(t)[1]
    return (t[np.argmax(c <= 0.25)] if c.min() <= 0.25 else None), c.min()


for year, row in d.iterrows():                # 1 June to 31 December
    day, cmin = run(row[order[:7]].to_numpy(float))
    print(f"{year:.0f} ({row.year_total:6.2f}): lowest c/c0 {cmin:.2f}, safe:",
          f"day {day:.0f}" if day is not None else "not this year")
mean = d[order].mean().to_numpy()[:7]         # the average year, June to Dec
print(f"mean year ({mean.sum():.1f} in Jun-Dec): safe on day {run(mean)[0]:.0f}")
k = brentq(lambda k: run(k * mean)[1] - 0.25, 0.3, 2.0)
print(f"mean year scaled: safe by 31 Dec only if June-December bring"
      f" {k * mean.sum():.0f} million m^3 or more")
