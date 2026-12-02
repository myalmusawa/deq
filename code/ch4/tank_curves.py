# Figure 4.3.2 and the roof tank of Example 4.3.1.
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

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("4.3.2", 1, 2, size=(10, 3.8), gridspec_kw=dict(width_ratios=[1, 1.15]))
S, C = ax
# left: the four tanks (sketch), water up to 1.6 of a height of 1.9
yy = np.linspace(0.001, 1.9, 60)
shapes = {"cylinder": (TANK, lambda y: 0.5 + 0 * y), "cone": (ORANGE, lambda y: 0.55 * y / 1.6 + 0.0),
          "water clock": (TEAL, lambda y: 0.6 * (y / 1.9) ** 0.25)}
for i, (name, (colour, half)) in enumerate(shapes.items()):
    x0 = 1.8 * i + 0.6
    w = half(yy)
    full = yy <= 1.6
    S.fill_betweenx(yy[full], x0 - w[full], x0 + w[full], color=colour, alpha=0.2, lw=0)
    S.plot(x0 - w, yy, color=INK, lw=1.2); S.plot(x0 + w, yy, color=INK, lw=1.2)
    if name == "cylinder":
        S.plot([x0 - 0.5, x0 + 0.5], [0, 0], color=INK, lw=1.2)
    S.text(x0, -0.3, name, ha="center", fontsize=8)
th = np.linspace(0, 2 * np.pi, 200)
x0 = 1.8 * 3 + 0.6
water = 0.6 + 0.6 * np.sin(th) <= 0.95
S.fill(x0 + 0.6 * np.cos(th[water]), 0.6 + 0.6 * np.sin(th[water]), color=EPID, alpha=0.15, lw=0)
S.plot(x0 + 0.6 * np.cos(th), 0.6 + 0.6 * np.sin(th), color=INK, lw=1.2)
S.text(x0, -0.3, "sphere", ha="center", fontsize=8)
S.set(xlim=(-0.2, 7.4), ylim=(-0.5, 2.0), aspect="equal")
S.axis("off")
# right: height against time, as fractions of the start height and of the emptying time
C.axhline(0.5, color="0.75", ls="--", lw=1, xmax=1 / 1.05)
for name, colour, ls in (("cyl", TANK, "-"), ("cone", ORANGE, "-"), ("clock", TEAL, "-"), ("sphere", EPID, "--")):
    d = read(DATA / f"tank_{name}.csv")
    C.plot(d["t"], d["h"], color=colour, ls=ls, lw=2)
for x0, colour in ((0.293, TANK), (0.5, TEAL), (0.823, ORANGE)):
    C.plot([x0], [0.5], "o", color=colour, ms=4)
C.set(xlim=(0, 1.05), ylim=(0, 1.08), xticks=[0, 0.293, 0.5, 0.823, 1], xticklabels=["0", "0.29", "0.5", "0.82", "1"],
      yticks=[0, 0.5, 1], xlabel="$t/T$", ylabel="$h/H$")
left(C)
show(fig)
