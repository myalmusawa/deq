# Figures 3.6.1 and 3.6.2 -- 222 published readings of a mug of hot water cooling for 221 minutes
# (Stan Wagon, data set CoolingWater in the R package mosaicData; see the data sources).
# The data do not give the room temperature; we assume Ta = 22 C and check 20 and 24 as well.
# Model 1 (Newton):    u' = -k u,            u = T - Ta.
# Model 2 (Bernoulli): u' = -a u - b u^2,    u = a u0 e^(-a t) / (a + b u0 (1 - e^(-a t))).
import numpy as np
from pathlib import Path
from scipy.optimize import curve_fit

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "ch3"
raw = np.loadtxt(DATA / "cooling_water_wagon.csv", delimiter=",", skiprows=1)
t, T = raw[:, 1], raw[:, 2]

def fits(Ta):
    newton = lambda t, u0, k: Ta + u0 * np.exp(-k * t)
    def bern(t, u0, a, b):
        E = np.exp(-a * t)
        return Ta + a * u0 * E / (a + b * u0 * (1 - E))
    pn, _ = curve_fit(newton, t, T, p0=[75, 0.02])
    pb, _ = curve_fit(bern, t, T, p0=[75, 0.01, 0.0003], maxfev=20000)
    return newton, pn, bern, pb

def two_readings(t1, Ta, dt=5):            # the method of the case study
    T1, T2 = T[t == t1][0], T[t == t1 + dt][0]
    k = np.log((T1 - Ta) / (T2 - Ta)) / dt
    return np.log((T[0] - Ta) / (T1 - Ta)) / k

for Ta in (20, 22, 24):
    newton, pn, bern, pb = fits(Ta)
    en, eb = T - newton(t, *pn), T - bern(t, *pb)
    est = [round(float(two_readings(x, Ta)), 1) for x in (30, 60, 100)]
    print(f"Ta = {Ta}: mean |error| Newton {np.mean(abs(en)):.2f}, Bernoulli {np.mean(abs(eb)):.2f}"
          f" (rms {np.sqrt(np.mean(en**2)):.2f}, {np.sqrt(np.mean(eb**2)):.2f});"
          f" two readings at 30, 60, 100 min give {est}")

Ta = 22
newton, pn, bern, pb = fits(Ta)
u0, a, b = pb
print(f"Ta = 22: Newton k = {pn[1]:.4f};  Bernoulli a = {a:.5f}, b = {b:.6f}")
elapsed = lambda Tx: np.log((T[0] - Ta) * (a + b * (Tx - Ta)) / ((Tx - Ta) * (a + b * (T[0] - Ta)))) / a
print("one reading + calibrated Bernoulli law:",
      [(x, round(float(elapsed(T[t == x][0])), 1)) for x in (10, 30, 60, 100, 150)])

# local cooling constant: slope of ln(T - Ta) over 11-minute windows
# (near 26 C the water cools only 0.04 C per minute and the readings are rounded
#  to 0.1 C, so the last values move between 0.008 and 0.011 with the window)
centres = np.arange(5, 216, 10)
loc = [-np.polyfit(t[abs(t - c) <= 5], np.log(T[abs(t - c) <= 5] - Ta), 1)[0] for c in centres]
np.savetxt(DATA / "wagon_localk.csv", np.c_[np.interp(centres, t, T), loc], delimiter=",",
           header="T,k", comments="", fmt="%.5f")
tt = np.linspace(0, 221, 443)
np.savetxt(DATA / "wagon_fits.csv", np.c_[tt, newton(tt, *pn), bern(tt, *pb)], delimiter=",",
           header="t,newton,bern", comments="", fmt="%.4f")
np.savetxt(DATA / "wagon_points.csv", np.c_[t[::3], T[::3]], delimiter=",", header="t,T",
           comments="", fmt="%.1f")
print("local k from", round(loc[0], 4), "near", round(float(T[5]), 1), "C to", round(loc[-1], 4),
      "near", round(float(np.interp(centres[-1], t, T)), 1), "C")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["wagon_fits.csv", "wagon_localk.csv", "wagon_points.csv"])
