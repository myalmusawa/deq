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

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["coffee_fit_curves.csv", "coffee_fit_points.csv"])
