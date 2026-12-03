# Figure 7.1.2 -- (a) the Duke recording (data/ch7/duke_spring.csv) and the fitted
# damped oscillation; (b) the logarithm of the heights of the maxima above the
# fitted equilibrium: a straight line of slope -rho if the damping were linear.
import numpy as np
from pathlib import Path
from scipy.optimize import curve_fit
from scipy.signal import find_peaks

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
t, y = np.loadtxt(DATA / "duke_spring.csv", delimiter=",", skiprows=5).T
model = lambda t, e, R, rho, w, d: e + R * np.exp(-rho * t) * np.cos(w * t - d)
p, _ = curve_fit(model, t, y, p0=[0.71, 0.2, 0.2, 5.8, 0])
e, R, rho = p[:3]
pk, _ = find_peaks(y)
la = np.log(y[pk] - e)
slope, icpt = np.polyfit(t[pk], la, 1)
first, last = np.polyfit(t[pk][:3], la[:3], 1)[0], np.polyfit(t[pk][-3:], la[-3:], 1)[0]
print(f"fit rho = {rho:.4f}; straight line through ln(heights): slope {slope:.4f}")
print(f"slope over the first three maxima {first:.3f}, over the last three {last:.3f}")
np.savetxt(DATA / "spring_fit.csv", np.c_[t, y, model(t, *p)], delimiter=",",
           header="t,y,fit", comments="", fmt="%.5f")
np.savetxt(DATA / "spring_peaks.csv", np.c_[t[pk], la, icpt + slope * t[pk]],
           delimiter=",", header="t,lnamp,line", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("7.1.2", 1, 2, size=(9, 3.4))
a.plot(t, y, ".", ms=2.5, color=GRAY, label="recording")
a.plot(t, model(t, *p), color=CAR, lw=1.2, label="fit")
a.set(xlabel="t (s)", ylabel="distance (m)", xlim=(0, 10))
a.legend(fontsize=8, frameon=False)
b.plot(t[pk], la, "o", color=CAR)
b.plot(t[pk], icpt + slope * t[pk], color=GRAY, ls="--")
b.set(xlabel="t (s)", ylabel="ln(height of maximum)")
left(a); left(b)
show(fig)
