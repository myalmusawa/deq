# Figure 5.5.2 -- two desalination tanks in series (Examples 5.5.2 and 5.5.4),
# illustrative values: residence times tau1 = 200 min and tau2 = 200 or
# 100 min; sea salinity rises from 40 to 42 kg/m^3 at t = 0.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

# the tanks: formulas of Theorem 5.5.1, checked against solve_ivp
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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("5.5.2", 1, 1, size=(5.5, 3.6))
a.plot(t, c1, color=TANK, lw=1.8, label="tank 1")
a.plot(t, c2_same, color=ORANGE, lw=1.8, label="tank 2, tau2 = 200")
a.plot(t, c2_small, color=TEAL, lw=1.4, ls="--", label="tank 2, tau2 = 100")
a.set(xlim=(0, 1200), ylim=(39.8, 42.2), xlabel="$t$ (min)", ylabel="kg/m$^3$")
a.legend(fontsize=8, frameon=False)
left(a)
show(fig)
