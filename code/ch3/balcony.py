# Figure 3.2.1 -- a cup and a roof water tank on a balcony whose temperature follows a daily cycle
#   A(t) = 32.6 + 5.9 sin(pi (t - 9) / 12)   (t in hours since midnight).
# 32.6 and 5.9 are the mid-value and half-range of the April 2024 monthly means of the daily minimum (26.7)
# and maximum (38.5) at Jazan station (NCM, in the MEWA Statistical Book 2024, data/ch3/ncm_jazan_2024.csv);
# the sine shape and the warmest hour (3 pm) are assumptions.
# Both obey T' = -k (T - A(t)).  The integrating factor gives the steady periodic part
#   M + a k / sqrt(k^2 + w^2) sin(w (t - 9) - phi),  phi = arctan(w / k),  w = pi / 12,
# plus a transient term C e^(-k t).
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch3"
DATA.mkdir(parents=True, exist_ok=True)
w = np.pi / 12
M, a = 32.6, 5.9
A = lambda t: M + a * np.sin(w * (t - 9))

def steady(t, k):
    phi = np.arctan(w / k)
    return M + a * k / np.hypot(k, w) * np.sin(w * (t - 9) - phi)

def cup(t, k=5.4, t0=10, T0=88):              # 0.09 per minute = 5.4 per hour
    return steady(t, k) + (T0 - steady(t0, k)) * np.exp(-k * (t - t0))

for k, name in ((5.4, "cup"), (0.2, "tank")):
    phi = np.arctan(w / k)
    print(f"{name}: factor {k / np.hypot(k, w):.4f}, amplitude {a * k / np.hypot(k, w):.3f},"
          f" lag {phi / w * 60:.1f} minutes")
print(f"cup at 10:30: formula {cup(10.5):.3f}", end="")
num = solve_ivp(lambda t, T: [-5.4 * (T[0] - A(t))], [10, 10.5], [88], rtol=1e-11, atol=1e-11)
print(f", numerical {num.y[0, -1]:.3f};  balcony then {A(10.5):.2f}")
tt = np.linspace(10, 13, 30001)
close = tt[np.abs(cup(tt) - A(tt)) >= 0.5][-1]
print(f"cup within 0.5 C of the balcony from {60 * (close - 10):.0f} minutes after pouring on")

t = np.linspace(0, 24, 961)
np.savetxt(DATA / "balcony_air.csv", np.c_[t, A(t)], delimiter=",", header="t,A",
           comments="", fmt="%.4f")
np.savetxt(DATA / "balcony_tank.csv", np.c_[t, steady(t, 0.2)], delimiter=",", header="t,T",
           comments="", fmt="%.4f")
tc = np.linspace(10, 24, 11201)
tc = tc[cup(tc) <= 46]                      # the cup enters the picture when it falls below 46
np.savetxt(DATA / "balcony_cup.csv", np.c_[tc, cup(tc)], delimiter=",",
           header="t,T", comments="", fmt="%.4f")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["balcony_air.csv", "balcony_cup.csv", "balcony_tank.csv"])
