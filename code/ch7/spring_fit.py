# Section 7.1: estimating m x'' + c x' + k x = 0 from a recording of a real
# spring (data/ch7/duke_spring.csv, Duke University CCP; m = 0.55 kg).
import numpy as np
from pathlib import Path
from scipy.optimize import curve_fit
from scipy.signal import find_peaks

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
t, y = np.loadtxt(DATA / "duke_spring.csv", delimiter=",", skiprows=5).T
m = 0.55
peaks, _ = find_peaks(y)                        # the maxima of the recording
Td = np.diff(t[peaks]).mean()                   # mean time between maxima
model = lambda t, e, R, rho, w, d: e + R * np.exp(-rho * t) * np.cos(w * t - d)
p, _ = curve_fit(model, t, y, p0=[0.71, 0.2, 0.2, 2 * np.pi / Td, 0])
e, R, rho, wd = p[:4]
amp = y[peaks] - e                              # heights of the maxima
print("time between maxima:", np.round(np.diff(t[peaks]), 3), "mean", Td)
print("successive ratios:", np.round(amp[1:] / amp[:-1], 3))
print(f"fit: equilibrium {e:.4f} m, rho = {rho:.4f} 1/s, omega_d = {wd:.4f}")
print(f"k = m(omega_d^2 + rho^2) = {m * (wd**2 + rho**2):.2f} N/m, "
      f"c = 2 m rho = {2 * m * rho:.3f} N s/m")
print(f"zeta = {rho / np.hypot(wd, rho):.4f}")
print(f"rms misfit {1000 * np.sqrt(np.mean((model(t, *p) - y)**2)):.1f} mm")
