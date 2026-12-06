# Figure 7.2.1 -- the amplification G(r) = 1/sqrt((1 - r^2)^2 + (2 zeta r)^2)
# of a forced oscillator against r = omega/omega0, for five values of zeta.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
DATA.mkdir(parents=True, exist_ok=True)

r = np.linspace(0, 3, 601)
zetas = (0.1, 0.2, 0.306, 0.5, 1.0)
G = {z: 1 / np.sqrt((1 - r**2)**2 + (2 * z * r)**2) for z in zetas}
for z in zetas:
    rr = np.sqrt(max(1 - 2 * z**2, 0))
    gm = 1 / (2 * z * np.sqrt(1 - z**2)) if z < 1 / np.sqrt(2) else 1.0
    print(f"zeta = {z}: G peak {gm:.3f} at r = {rr:.3f}")
np.savetxt(DATA / "freq_gain.csv", np.c_[[r] + [G[z] for z in zetas]].T,
           delimiter=",", comments="", fmt="%.5f",
           header="r," + ",".join(f"G{i}" for i in range(5)))

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, a = figure("7.2.1", 1, 1, size=(5.5, 3.4))
for z, col in zip(zetas, (ORANGE, TEAL, CAR, TANK, GRAY)):
    a.plot(r, G[z], color=col, lw=1.4, label=f"zeta = {z}")
a.set(xlabel="r = omega / omega0", ylabel="G", ylim=(0, 5.5))
a.legend(fontsize=8, frameon=False)
left(a)
show(fig)
