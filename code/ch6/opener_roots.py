# Chapter 6 opener (an original drawing from the formulas): the car x'' + c x' + 5x = 0
# from x(0) = 0.1 at rest, for four dampers c = 0, 2, 2 sqrt(5), 6 (illustrative
# values), with the roots of r^2 + c r + 5 = 0 that decide each motion (section 6.2).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch6"
DATA.mkdir(parents=True, exist_ok=True)

t = np.linspace(0, 6, 301)
s5 = np.sqrt(5)
x = {"c0": 0.1 * np.cos(s5 * t),
     "c2": np.exp(-t) * (0.1 * np.cos(2 * t) + 0.05 * np.sin(2 * t)),
     "ccr": 0.1 * np.exp(-s5 * t) * (1 + s5 * t),
     "c6": 0.125 * np.exp(-t) - 0.025 * np.exp(-5 * t)}
for c, name in [(0, "c0"), (2, "c2"), (2 * s5, "ccr"), (6, "c6")]:
    r = np.roots([1, c, 5])
    # check: x'' + c x' + 5x = 0 numerically, and x(0) = 0.1
    xx = x[name]
    res = np.gradient(np.gradient(xx, t), t) + c * np.gradient(xx, t) + 5 * xx
    print(f"c = {c:5.3f}: roots {np.round(r, 3)}, x(0) = {xx[0]:.3f}, "
          f"largest residual {np.abs(res[5:-5]).max():.1e}")
np.savetxt(DATA / "opener_motion.csv", np.c_[t, x["c0"], x["c2"], x["ccr"], x["c6"]],
           delimiter=",", header="t,c0,c2,ccr,c6", comments="", fmt="%.5f")
