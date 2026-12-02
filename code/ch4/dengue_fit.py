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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("4.5.2", 2, 1, size=(6.4, 5.2), sharex=True, gridspec_kw=dict(height_ratios=[1.75, 1]))
T, B = ax
fit, pts = read(DATA / "dengue_month_fit.csv"), read(DATA / "dengue_month_points.csv")
inside, outside = pts["m"] <= 9, pts["m"] >= 10
for a in ax:
    a.axvspan(9.5, 12.5, color="#E7E4D8", alpha=0.6, lw=0)
T.semilogy(fit["m"][fit["m"] <= 9.5], fit["fit"][fit["m"] <= 9.5], color=EPID, alpha=0.7, lw=1.6)
T.semilogy(fit["m"][fit["m"] >= 9.5], fit["fit"][fit["m"] >= 9.5], color=EPID, alpha=0.7, ls="--", lw=1.6)
T.plot(pts["m"][inside], pts["cases"][inside], "o", color=EPID, ms=4.5)
T.plot(pts["m"][outside], pts["cases"][outside], "o", mfc="white", mec=EPID, ms=4.5)
T.text(11, 2600, "outside the fit", color="0.4", fontsize=8, ha="center", va="top")
T.set(ylim=(20, 3000), ylabel="cases")
T.set_yticks([30, 100, 300, 1000, 3000], ["30", "100", "300", "1000", "3000"])
B.axhline(0, color="0.65", lw=1)
B.vlines(pts["m"][inside], 0, pts["res"][inside], color=EPID, lw=2.4)
B.vlines(pts["m"][outside], 0, pts["res"][outside], color=EPID, alpha=0.45, lw=2.4)
B.set(xlim=(0.5, 12.5), ylim=(-0.5, 1.4), xticks=range(1, 13), yticks=[-0.5, 0, 0.5, 1], xlabel="month", ylabel="residual")
for a in ax:
    left(a)
show(fig)
