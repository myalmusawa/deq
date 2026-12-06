# Figure 5.5.3 -- a tablet (Example 5.5.5), illustrative values: gut
# G' = -ka G, body A' = ka G - k A, dose 500 mg, ka = 1 per hour, half-life
# 8 h (k = ln 2 / 8) and volume of distribution 35 L as in Example 4.1.2.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

# the tablet
D, ka, k, V = 500.0, 1.0, np.log(2) / 8, 35.0
th = np.linspace(0, 24, 481)
G = D * np.exp(-ka * th)
A = D * ka / (ka - k) * (np.exp(-k * th) - np.exp(-ka * th))
s = solve_ivp(lambda t, u: [-ka * u[0], ka * u[0] - k * u[1]], (0, 24), [D, 0],
              t_eval=th, rtol=1e-10, atol=1e-10)
print(f"tablet: largest difference formula - solve_ivp {abs(s.y[1] - A).max():.1e} mg")
tp = np.log(ka / k) / (ka - k)
Ap = D * ka / (ka - k) * (np.exp(-k * tp) - np.exp(-ka * tp))
print(f"peak at t = ln(ka/k)/(ka - k) = {tp:.2f} h: {Ap:.0f} mg in the body, "
      f"{Ap / V:.1f} mg/L in the blood")
print(f"left in the gut then: {D * np.exp(-ka * tp):.0f} mg; in the body after 24 h: "
      f"{A[-1]:.0f} mg")
np.savetxt(DATA / "cascade_tablet.csv", np.c_[th, G, A], delimiter=",",
           header="t,G,A", comments="", fmt="%.4f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b = figure("5.5.3", 1, 1, size=(5.5, 3.6))
b.plot(th, G, color=GRAY, lw=1.6, label="gut G")
b.plot(th, A, color=EPID, lw=1.8, label="body A")
b.plot([tp], [Ap], "o", color=INK, ms=4)
b.set(xlim=(0, 24), ylim=(0, 520), xlabel="$t$ (h)", ylabel="mg")
b.legend(fontsize=8, frameon=False)
left(b)
show(fig)
