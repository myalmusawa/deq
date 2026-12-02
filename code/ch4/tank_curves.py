# Figure 4.3.1 and the roof tank of Example 4.3.1.
# Normalised level h/H against t/T (T = time to empty) for four tank shapes, from
# t(h) = integral of A(s)/sqrt(s) from h to H, divided by the same integral from 0 to H.
# Roof tank (illustrative values): cylinder of diameter 1.2 m, water 1.5 m deep, outlet 2 cm wide,
# discharge coefficient 0.6:  h' = -k sqrt(h),  k = c a sqrt(2 g) / A.
import numpy as np
from pathlib import Path
from scipy.integrate import quad

DATA = Path(__file__).resolve().parents[2] / "data" / "ch4"
shapes = {"cyl": (lambda h: 1.0, 1.0), "cone": (lambda h: h**2, 1.0),
          "clock": (lambda h: np.sqrt(h), 1.0), "sphere": (lambda h: 2 * h - h**2, 2.0)}
for name, (A, H) in shapes.items():
    f = lambda s: A(s) / np.sqrt(s)
    total = quad(f, 0, H)[0]
    h = np.linspace(H, 0, 401)
    t = np.array([quad(f, x, H)[0] for x in h]) / total
    np.savetxt(DATA / f"tank_{name}.csv", np.c_[t, h / H], delimiter=",", header="t,h",
               comments="", fmt="%.5f")
    half = quad(f, H / 2, H)[0] / total
    print(f"{name:7s} top half empties in {half:.3f} of the total time")

g, D, H, d, c = 9.81, 1.2, 1.5, 0.02, 0.6
A, a = np.pi * D**2 / 4, np.pi * d**2 / 4
k = c * a * np.sqrt(2 * g) / A
T = 2 * np.sqrt(H) / k
print(f"roof tank: volume {A * H * 1000:.0f} L, k = {k:.3e} m^0.5/s, empty in {T / 60:.1f} min,"
      f" top half {(1 - 2**-0.5) * T / 60:.1f} min, bottom half {T / np.sqrt(2) / 60:.1f} min")
print(f"flow at the start {c * a * np.sqrt(2 * g * H) * 60000:.0f} L/min, mean {A * H / T * 60000:.0f} L/min")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, [
        "tank_clock.csv", "tank_cone.csv", "tank_cyl.csv",
        "tank_sphere.csv"])
