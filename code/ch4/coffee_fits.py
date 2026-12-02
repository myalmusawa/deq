# Figure 4.5.3: Newton's law fitted to the coffee readings (Section 1.1) with the room temperature
# left free and held at the measured 21.7 C; curves extended to 120 minutes, and the residuals.
# The fits themselves are those of the experiment code/ch4/coffee_fit.py.
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.optimize import curve_fit

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "ch4"
d = pd.read_csv(ROOT / "data" / "ch1" / "coffee_readings.csv")
t, T = d.t.to_numpy(), d["T"].to_numpy()
newton = lambda t, Ta, T0, k: Ta + (T0 - Ta) * np.exp(-k * t)
fixed = lambda t, T0, k: newton(t, 21.7, T0, k)
pf, _ = curve_fit(newton, t, T, p0=[22, 85, 0.03])
px, _ = curve_fit(fixed, t, T, p0=[85, 0.03])
tt = np.linspace(0, 120, 241)
pd.DataFrame({"t": tt, "free": newton(tt, *pf), "fixed": fixed(tt, *px)}).to_csv(
    DATA / "coffee_fit_curves.csv", index=False, float_format="%.3f")
pd.DataFrame({"t": t, "T": T, "res_free": T - newton(t, *pf), "res_fixed": T - fixed(t, *px)}).to_csv(
    DATA / "coffee_fit_points.csv", index=False, float_format="%.3f")
# the same model through ln(T - 21.7): a straight line, but with other weights
b, a = np.polyfit(t, np.log(T - 21.7), 1)
print(f"free: Ta = {pf[0]:.2f}, k = {pf[2]:.4f};  fixed: k = {px[1]:.4f};  log-linear with Ta = 21.7:"
      f" k = {-b:.4f}, T0 = {21.7 + np.exp(a):.1f}")
print(f"at 48 min: free {newton(48, *pf):.1f}, fixed {fixed(48, *px):.1f}, reading {T[-1]}")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("4.5.3", 1, 2, size=(9.6, 3.8), gridspec_kw=dict(width_ratios=[1.45, 1]))
L, R = ax
c, p = read(DATA / "coffee_fit_curves.csv"), read(DATA / "coffee_fit_points.csv")
L.axvspan(0, 48, color="#E7E4D8", alpha=0.6, lw=0)
for y in (21.7, 34.63):
    L.axhline(y, color="0.7", ls=":", lw=1)
L.plot(c["t"], c["free"], color=ORANGE, lw=1.8)
L.plot(c["t"], c["fixed"], color=COFFEE, lw=1.8)
L.plot(p["t"], p["T"], "o", color=INK, ms=2.5)
L.text(121, 35.6, "room free", color=ORANGE, fontsize=8, va="center")
L.text(121, 23.9, "room 21.7", color=COFFEE, fontsize=8, va="center")
L.text(24, 86, "readings", color="0.4", fontsize=8, ha="center", va="center")
L.set(xlim=(0, 120), ylim=(15, 90), xticks=[0, 48, 80, 120], yticks=[21.7, 34.6, 60, 85.6], xlabel="$t$", ylabel="$T$")
R.axhline(0, color="0.65", lw=1)
R.plot(p["t"], p["res_fixed"], "-o", color=COFFEE, ms=3, lw=1.4)
R.plot(p["t"], p["res_free"], "-s", color=ORANGE, ms=3, lw=1.4)
R.set(xlim=(0, 48), ylim=(-2.5, 3.2), xticks=range(0, 49, 12), yticks=range(-2, 4), xlabel="$t$", ylabel="residual")
for x in ax:
    left(x)
show(fig)
