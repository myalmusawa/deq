# Figure 4.5.2 and Example 4.5.2: reported dengue cases in the Kingdom by month, 2024 (MoH yearbook),
# with a straight line fitted to ln(cases) for January-September; and the annual series 2020-2024.
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "ch4"
d = pd.read_csv(DATA / "moh_dengue.csv", comment="#", names=["kind", "period", "cases"])
mon = d[d.kind == "month2024"]
m, y = mon.period.to_numpy().astype(float), mon.cases.to_numpy().astype(float)
print("total of the months:", int(y.sum()))

M = 9                                            # January to September
b, a = np.polyfit(m[:M], np.log(y[:M]), 1)
res = np.log(y) - (a + b * m)
print(f"Jan-Sep: rate {b:.3f} per month, half-life {np.log(2) / -b:.2f} months,"
      f" rms of ln-residuals {np.sqrt(np.mean(res[:M]**2)):.2f}")
print("  residuals (ln):", np.round(res, 2))
print("  factor exp(res):", np.round(np.exp(res), 2))
for lo, hi in [(0, 6), (6, 9)]:
    bb, aa = np.polyfit(m[lo:hi], np.log(y[lo:hi]), 1)
    rr = np.log(y[lo:hi]) - (aa + bb * m[lo:hi])
    print(f"months {lo + 1}-{hi}: rate {bb:.3f}, half-life {np.log(2) / -bb:.2f},"
          f" rms {np.sqrt(np.mean(rr**2)):.2f}")
print(f"June to July: x{y[6] / y[5]:.3f}")

pd.DataFrame({"m": m, "cases": y, "res": res}).to_csv(DATA / "dengue_month_points.csv",
                                                      index=False, float_format="%.4f")
mm = np.linspace(0.6, 12.4, 60)
pd.DataFrame({"m": mm, "fit": np.exp(a + b * mm)}).to_csv(DATA / "dengue_month_fit.csv",
                                                          index=False, float_format="%.3f")

ann = d[d.kind == "annual"]
yr, c = ann.period.to_numpy().astype(int), ann.cases.to_numpy().astype(float)
bb, aa = np.polyfit(yr[:3] - 2020, np.log(c[:3]), 1)
print(f"annual 2020-2022: r = {bb:.3f}; predicted 2023 {np.exp(aa + 3 * bb):.0f} (reported {c[3]:.0f}),"
      f" 2024 {np.exp(aa + 4 * bb):.0f} (reported {c[4]:.0f})")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["dengue_month_fit.csv", "dengue_month_points.csv"])
