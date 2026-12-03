# Figure 7.2.1 -- (a) the amplification G(r) = 1/sqrt((1 - r^2)^2 + (2 zeta r)^2) of
# a forced oscillator against r = omega/omega0; (b) the transmissibility
# T(r) = sqrt(1 + (2 zeta r)^2) G(r) of a car driven by the road, for several zeta.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
DATA.mkdir(parents=True, exist_ok=True)

r = np.linspace(0, 3, 601)
zetas = (0.1, 0.2, 0.306, 0.5, 1.0)
G = {z: 1 / np.sqrt((1 - r**2)**2 + (2 * z * r)**2) for z in zetas}
T = {z: np.sqrt(1 + (2 * z * r)**2) * G[z] for z in zetas}
for z in zetas:
    rr = np.sqrt(max(1 - 2 * z**2, 0))
    gm = 1 / (2 * z * np.sqrt(1 - z**2)) if z < 1 / np.sqrt(2) else 1.0
    print(f"zeta = {z}: G peak {gm:.3f} at r = {rr:.3f}; "
          f"T peak {T[z].max():.3f} at r = {r[T[z].argmax()]:.3f}; "
          f"T(sqrt 2) = {np.sqrt(1 + 8 * z**2) / np.sqrt((1 - 2)**2 + 8 * z**2):.3f}")
np.savetxt(DATA / "freq_response.csv",
           np.c_[[r] + [G[z] for z in zetas] + [T[z] for z in zetas]].T,
           delimiter=",", comments="", fmt="%.5f",
           header="r," + ",".join(f"G{i}" for i in range(5)) + ","
           + ",".join(f"T{i}" for i in range(5)))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("7.2.1", 1, 2, size=(9, 3.4))
for z, col in zip(zetas, (ORANGE, TEAL, CAR, TANK, GRAY)):
    a.plot(r, G[z], color=col, lw=1.4, label=f"zeta = {z}")
    b.plot(r, T[z], color=col, lw=1.4)
a.set(xlabel="r = omega / omega0", ylabel="G", ylim=(0, 5.5))
b.set(xlabel="r = omega / omega0", ylabel="T", ylim=(0, 5.5))
b.axvline(np.sqrt(2), color="k", lw=0.6, ls=":")
a.legend(fontsize=8, frameon=False)
left(a); left(b)
show(fig)
