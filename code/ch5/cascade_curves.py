# Figure 5.5.2 -- two cascades solved in order (Section 5.5), with illustrative values.
# (a) Two desalination tanks in series (Example 5.1.3): residence times tau1 = 200 min
#     and tau2 = 200 or 100 min; sea salinity rises from 40 to 42 kg/m^3 at t = 0.
# (b) A tablet: gut G' = -ka G, body A' = ka G - k A, dose 500 mg, ka = 1 per hour,
#     half-life 8 h (k = ln 2 / 8) and volume of distribution 35 L as in Example 4.1.2.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

# (a) the tanks: formulas of Theorem 5.5.1, checked against solve_ivp
t = np.linspace(0, 1200, 601)
c1 = 42 - 2 * np.exp(-t / 200)
c2_same = 42 - 2 * (1 + t / 200) * np.exp(-t / 200)          # tau2 = 200
c2_small = 42 - 4 * np.exp(-t / 200) + 2 * np.exp(-t / 100)   # tau2 = 100
for tau2, c2 in ((200, c2_same), (100, c2_small)):
    s = solve_ivp(lambda t, c: [(42 - c[0]) / 200, (c[0] - c[1]) / tau2], (0, 1200),
                  [40, 40], t_eval=t, rtol=1e-10, atol=1e-12)
    print(f"tau2 = {tau2}: largest difference formula - solve_ivp "
          f"{abs(s.y[1] - c2).max():.1e}")
i = 100                                                       # t = 200 min
print(f"at t = 200 min: c1 = {c1[i]:.2f}, c2 = {c2_same[i]:.2f} (tau2 = 200), "
      f"{c2_small[i]:.2f} (tau2 = 100)")
np.savetxt(DATA / "cascade_tanks.csv", np.c_[t, c1, c2_same, c2_small], delimiter=",",
           header="t,c1,c2same,c2small", comments="", fmt="%.5f")

# (b) the tablet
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
fig, ax = figure("5.5.2", 1, 2, size=(10, 3.8))
ax[0].plot(t, c1, color=TANK, lw=1.8, label="tank 1")
ax[0].plot(t, c2_same, color=ORANGE, lw=1.8, label="tank 2, tau2 = 200")
ax[0].plot(t, c2_small, color=TEAL, lw=1.4, ls="--", label="tank 2, tau2 = 100")
ax[0].set(xlim=(0, 1200), ylim=(39.8, 42.2), xlabel="$t$ (min)", ylabel="kg/m$^3$")
ax[0].legend(fontsize=8, frameon=False)
left(ax[0])
ax[1].plot(th, G, color=GRAY, lw=1.6, label="gut G")
ax[1].plot(th, A, color=EPID, lw=1.8, label="body A")
ax[1].plot([tp], [Ap], "o", color=INK, ms=4)
ax[1].set(xlim=(0, 24), ylim=(0, 520), xlabel="$t$ (h)", ylabel="mg")
ax[1].legend(fontsize=8, frameon=False)
left(ax[1])
show(fig)
