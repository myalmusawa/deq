# Section 8.7: theophylline by mouth every T hours. One compartment with
# first-order absorption; the label's values in data/ch8/theophylline_label.csv.
import csv
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

f = Path(__file__).resolve().parents[2] / "data/ch8/theophylline_label.csv"
lab = {r[0]: r[1:] for r in csv.reader(l for l in open(f) if l[0] != "#")}
V, ka = float(lab["vd"][0]) * 70, 2.0          # 70 kg, ka: illustrative

def level(D, T, thalf, t):                      # (8.7.3): n doses by time t
    k = np.log(2) / thalf
    n = np.floor(t / T) + 1
    th = t - (n - 1) * T
    S = lambda r: (np.exp(-r * th) * (1 - np.exp(-r * n * T))
                   / (1 - np.exp(-r * T)))
    return D * ka / (V * (ka - k)) * (S(k) - S(ka))

t = np.linspace(0, 12, 12001)
c = level(350, 1e6, 8.7, t)                     # one dose of 5 mg/kg
print(f"one 350 mg dose: peak {c.max():.1f} mg/L at {t[c.argmax()]:.1f} h")
print("half-life  mg/day  peak  trough  90% after (h)")
for thalf, day in ((8.7, 600), (12.8, 600), (5.8, 600), (19, 600), (19, 400),
                  (32, 400)):
    t = np.linspace(400, 408, 8001)             # long after the first dose
    c = level(day / 3, 8, thalf, t)
    print(f"{thalf:9.1f} {day:7d} {c.max():5.1f} {c.min():7.1f}"
          f" {np.log(10) * thalf / np.log(2):9.0f}")
k, D, y, err = np.log(2) / 8.7, 200.0, [0.0, 0.0], 0.0
for n in range(9):                              # nine doses, by restarting
    y[0] += D                                   # the dose joins the gut
    s = solve_ivp(lambda t, u: [-ka * u[0], ka * u[0] - k * u[1]],
                  (8 * n, 8 * n + 8), y, rtol=1e-9, atol=1e-9, dense_output=True)
    tt = np.linspace(8 * n, 8 * n + 7.999, 50)
    err = max(err, np.abs(s.sol(tt)[1] / V - level(D, 8, 8.7, tt)).max())
    y = list(s.y[:, -1])
print(f"restarted solver against the formula: largest difference {err:.1e}")
