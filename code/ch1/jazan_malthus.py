from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parents[2] / "data"   # the book's data folder
# year, total, Saudis, non-Saudis (GASTAT); the files list their sources
cen = np.loadtxt(DATA / "ch1/gastat_jazan_census.csv", delimiter=",")
est = np.loadtxt(DATA / "ch1/gastat_jazan_estimates.csv", delimiter=",")
rate = lambda P1, P2, dt: np.log(P2 / P1) / dt

(y0, p0), (y1, p1), (y2, p2) = cen[:, :2]
r = rate(p0, p1, y1 - y0)                       # from 2004 and 2010
pred = p1 * np.exp(r * (y2 - y1))               # forecast for 2022
print(f"r = {r:.5f} per year, doubling time {np.log(2) / r:.1f} years")
print(f"2022: forecast {pred:,.0f}, census {p2:,.0f}, "
      f"error {100 * (pred / p2 - 1):+.1f}%")
print(f"2010-2022 from the censuses: r = {rate(p1, p2, 12):.5f}")

E = {int(row[0]): row[1:] for row in est}       # year -> (total, S, non-S)
for a, b in [(2010, 2022), (2010, 2016), (2016, 2022)]:
    tot, sa, ns = rate(E[a], E[b], b - a)
    print(f"revised {a}-{b}: total {tot:.4f}, Saudis {sa:.4f}, "
          f"non-Saudis {ns:+.4f}")
