# Chapter 7 opener (an original drawing from the formula): the amplification
# G(r) = 1/sqrt((1 - r^2)^2 + (2 zeta r)^2) for seven damping ratios.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
DATA.mkdir(parents=True, exist_ok=True)
r = np.linspace(0, 2.5, 501)
zetas = (0.06, 0.1, 0.15, 0.25, 0.4, 0.7, 1.0)
cols = [r] + [1 / np.sqrt((1 - r**2)**2 + (2 * z * r)**2) for z in zetas]
np.savetxt(DATA / "opener_res.csv", np.c_[cols].T, delimiter=",", comments="",
           header="r," + ",".join(f"z{i}" for i in range(len(zetas))), fmt="%.5f")
for z, c in zip(zetas, cols[1:]):
    print(f"zeta = {z}: peak {c.max():.2f} at r = {r[c.argmax()]:.3f}")
