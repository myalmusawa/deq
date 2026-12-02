# Figure 4.5.1, Table 4.5.1 and Example 4.5.1: Saudi population of Jazan region, 2010-2022
# (revised GASTAT series, data/ch1/gastat_jazan_estimates.csv), fitted by Malthus and by the logistic model.
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.optimize import curve_fit

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "ch4"
d = pd.read_csv(ROOT / "data" / "ch1" / "gastat_jazan_estimates.csv", comment="#",
                names=["year", "total", "saudi", "non_saudi"])
t = d.year.to_numpy() - 2010
P = d.saudi.to_numpy() / 1e6                     # millions


def malthus(t, P0, r):
    return P0 * np.exp(r * t)


def logistic(t, P0, r, K):
    return K / (1 + (K / P0 - 1) * np.exp(-r * t))


def rms(res):
    return np.sqrt(np.mean(res**2)) * 1e6        # persons


# Example 4.5.1: the straight line through (t, ln P)
(b, a), cov = np.polyfit(t, np.log(P), 1, cov=True)
print(f"log-linear: r = {b:.5f} +- {np.sqrt(cov[0, 0]):.5f}, P0 = {np.exp(a) * 1e6:.0f},"
      f" doubling {np.log(2) / b:.1f} yr")
print("  relative residuals %:", np.round(100 * (np.log(P) - a - b * t), 2))

pm, cm = curve_fit(malthus, t, P, p0=[0.75, 0.02])
pl, cl = curve_fit(logistic, t, P, p0=[0.75, 0.03, 3.0], maxfev=20000)
em, el = np.sqrt(np.diag(cm)), np.sqrt(np.diag(cl))
print(f"Malthus:  P0 = {pm[0]:.4f}, r = {pm[1]:.5f} +- {em[1]:.5f}, rms {rms(P - malthus(t, *pm)):.0f}")
print(f"logistic: P0 = {pl[0]:.4f}, r = {pl[1]:.4f} +- {el[1]:.4f}, K = {pl[2]:.2f} +- {el[2]:.2f},"
      f" rms {rms(P - logistic(t, *pl)):.0f}")
for yr in [2030, 2040, 2060]:
    print(f"  {yr}: Malthus {malthus(yr - 2010, *pm):.2f}, logistic {logistic(yr - 2010, *pl):.2f} million")

# Table 4.5.1: K held fixed, P0 and r fitted
rows = []
for K in [2, 3, 5, 10]:
    f = lambda t, P0, r: logistic(t, P0, r, K)
    p, _ = curve_fit(f, t, P, p0=[0.75, 0.03])
    rows.append((K, p, f))
    print(f"K = {K:>2}: r = {p[1]:.4f}, rms {rms(P - f(t, *p)):.0f}, 2040 {f(30, *p):.2f}, 2060 {f(50, *p):.2f}")

# figure data
tt = np.linspace(0, 50, 201)
cols = {"year": 2010 + tt, "malthus": malthus(tt, *pm), "logistic": logistic(tt, *pl)}
for K, p, f in rows:
    if K in (2, 10):
        cols[f"K{K}"] = f(tt, *p)
pd.DataFrame(cols).to_csv(DATA / "jazan_fit_curves.csv", index=False, float_format="%.5f")
pd.DataFrame({"year": d.year, "P": P,
              "res_malthus": (P - malthus(t, *pm)) * 1000,
              "res_logistic": (P - logistic(t, *pl)) * 1000}).to_csv(
    DATA / "jazan_fit_points.csv", index=False, float_format="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("4.5.1", 1, 2, size=(9.6, 3.8), gridspec_kw=dict(width_ratios=[1.5, 1]))
L, R = ax
c, p = read(DATA / "jazan_fit_curves.csv"), read(DATA / "jazan_fit_points.csv")
L.axvspan(2010, 2022, color="#E7E4D8", alpha=0.6, lw=0)
for col in ("K2", "K10"):
    L.plot(c["year"], c[col], color=TEAL, alpha=0.45, ls="--", lw=1.2)
L.plot(c["year"], c["malthus"], color=ORANGE, lw=1.8)
L.plot(c["year"], c["logistic"], color=TEAL, lw=1.8)
L.plot(p["year"], p["P"], "o", color=INK, ms=2.5)
for y, text, colour in ((2.53, "Malthus", ORANGE), (1.94, "logistic", TEAL), (2.35, "$K=10$", TEAL), (1.68, "$K=2$", TEAL)):
    L.text(2060.5, y, text, color=colour, fontsize=8, va="center")
L.text(2016, 2.5, "data", color="0.4", fontsize=8, ha="center")
L.set(xlim=(2010, 2060), ylim=(0.6, 2.7), xticks=[2010, 2022, 2040, 2060], yticks=[1, 1.5, 2, 2.5],
      xlabel="year", ylabel="millions")
R.axhline(0, color="0.65", lw=1)
R.plot(p["year"], p["res_malthus"], "-o", color=ORANGE, ms=3, lw=1.4)
R.plot(p["year"], p["res_logistic"], "-s", color=TEAL, ms=3, lw=1.4)
R.set(xlim=(2010, 2022), ylim=(-4.5, 5), xticks=[2010, 2014, 2018, 2022], yticks=range(-4, 5, 2),
      xlabel="year", ylabel="residual (thousands)")
for x in ax:
    left(x)
show(fig)
