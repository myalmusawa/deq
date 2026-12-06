# Figure 7.2.3 -- the transmissibility T(r) = sqrt(1 + (2 zeta r)^2) G(r) of a
# car driven by the road, against r = omega/omega0, for five values of zeta:
# every curve passes through T = 1 at r = sqrt 2 (Theorem 7.2.3).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
DATA.mkdir(parents=True, exist_ok=True)

r = np.linspace(0, 3, 601)
zetas = (0.1, 0.2, 0.306, 0.5, 1.0)
T = {z: np.sqrt(1 + (2 * z * r)**2) / np.sqrt((1 - r**2)**2 + (2 * z * r)**2)
     for z in zetas}
for z in zetas:
    print(f"zeta = {z}: T peak {T[z].max():.3f} at r = {r[T[z].argmax()]:.3f}; "
          f"T(sqrt 2) = {np.sqrt(1 + 8 * z**2) / np.sqrt(1 + 8 * z**2):.3f}")
np.savetxt(DATA / "freq_trans.csv", np.c_[[r] + [T[z] for z in zetas]].T,
           delimiter=",", comments="", fmt="%.5f",
           header="r," + ",".join(f"T{i}" for i in range(5)))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, b = figure("7.2.3", 1, 1, size=(5.5, 3.4))
for z, col in zip(zetas, (ORANGE, TEAL, CAR, TANK, GRAY)):
    b.plot(r, T[z], color=col, lw=1.4, label=f"zeta = {z}")
b.set(xlabel="r = omega / omega0", ylabel="T", ylim=(0, 5.5))
b.axvline(np.sqrt(2), color="k", lw=0.6, ls=":")
b.legend(fontsize=8, frameon=False)
left(b)
show(fig)
