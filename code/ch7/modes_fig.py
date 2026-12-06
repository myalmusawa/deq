# Figure 7.4.2 -- the first three buckling shapes sin(n pi x / L) of a column
# pinned at both ends; and the Euler load of a pine dowel (E = 1.24e6 psi),
# compared with its crushing load (4,800 psi along the grain).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
psi = 6894.757                                   # pascals in one psi
E, Fc = 1.24e6 * psi, 4800 * psi
d, Lc = 0.02, 1.0                                # a pine dowel, 2 cm by 1 m
Ic = np.pi * d**4 / 64
P1 = np.pi**2 * E * Ic / Lc**2
crush = Fc * np.pi * d**2 / 4
print(f"dowel: Euler load {P1:.0f} N (weight of {P1 / 9.81:.0f} kg), "
      f"crushing load {crush / 1000:.1f} kN; equal when L = "
      f"{np.pi * np.sqrt(E * Ic / crush):.3f} m")
s = np.linspace(0, 1, 201)
np.savetxt(DATA / "buckling_modes.csv",
           np.c_[s, np.sin(np.pi * s), np.sin(2 * np.pi * s), np.sin(3 * np.pi * s)],
           delimiter=",", header="s,m1,m2,m3", comments="", fmt="%.5f")
