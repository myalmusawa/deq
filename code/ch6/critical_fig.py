# Figure 6.7.1 -- (a) heat lost through insulation of thickness t, as a fraction of
# the bare pipe's loss, for three cases, with h = 10 (illustrative); (b) the
# critical radius k/h against h over the free-convection range 2-25 W/(m^2 K),
# for the conductivities in data/ch6/insulation_k.csv.
import csv
import numpy as np
from pathlib import Path
from scipy.optimize import brentq

DATA = Path(__file__).resolve().parents[2] / "data" / "ch6"
K = {}
with open(DATA / "insulation_k.csv") as fh:
    for row in csv.DictReader(fh):
        K[(row["material"].split()[0], row["mean_temp_C"])] = float(row["k_W_per_mK"])
foam, wool, pvc = K[("elastomeric", "45")], K[("glass", "50")], K[("PVC", "")]
print(f"k: foam {foam:.4f}, glass wool {wool:.3f}, PVC {pvc:.2f}")

def ratio(r2, r1, k, h):                         # Q(r2) / Q(r1), from (6.7.3)
    return (1 / (h * r1)) / (np.log(r2 / r1) / k + 1 / (h * r2))

h = 10.0
t = np.linspace(0, 0.03, 301)                    # insulation thickness, m
cases = [("foam6", 0.003, foam), ("foam15", 0.0075, foam), ("pvc15", 0.0075, pvc)]
cols = [1000 * t]
for name, r1, k in cases:
    q = ratio(r1 + t, r1, k, h)
    cols.append(q)
    rc = k / h
    msg = f"{name}: Bi = {h * r1 / k:.2f}, critical radius {1000 * rc:.1f} mm"
    if rc > r1:
        back = brentq(lambda r: ratio(r, r1, k, h) - 1, rc, 1.0)
        msg += (f", largest ratio {ratio(rc, r1, k, h):.3f}, back to bare at "
                f"thickness {1000 * (back - r1):.1f} mm")
    print(msg + f"; ratio at 8 mm {ratio(r1 + 0.008, r1, k, h):.3f}")
np.savetxt(DATA / "critical_ratio.csv", np.c_[cols].T, delimiter=",",
           header="t_mm,foam6,foam15,pvc15", comments="", fmt="%.5f")
hh = np.linspace(2, 25, 116)
np.savetxt(DATA / "critical_radius.csv",
           np.c_[hh, 1000 * foam / hh, 1000 * wool / hh, 1000 * pvc / hh],
           delimiter=",", header="h,foam,wool,pvc", comments="", fmt="%.4f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("6.7.1", 1, 2, size=(9, 3.4))
for c, lab, col in zip(cols[1:], ("foam on 6 mm tube", "foam on 15 mm pipe",
                                  "PVC on 15 mm pipe"), (TANK, ORANGE, GRAY)):
    a.plot(cols[0], c, color=col, lw=1.5, label=lab)
a.axhline(1, color="k", lw=0.6, ls=":")
a.set(xlabel="insulation thickness (mm)", ylabel="Q / Q bare", xlim=(0, 30))
a.legend(fontsize=8, frameon=False)
for k, lab, col in ((foam, "foam", TANK), (wool, "glass wool", ORANGE),
                    (pvc, "PVC", GRAY)):
    b.semilogy(hh, 1000 * k / hh, color=col, lw=1.5, label=lab)
for r in (3, 7.5):
    b.axhline(r, color="k", lw=0.6, ls=":")
b.set(xlabel="h (W/m^2 K)", ylabel="critical radius k/h (mm)", xlim=(2, 25))
b.legend(fontsize=8, frameon=False)
left(a); left(b)
show(fig)
