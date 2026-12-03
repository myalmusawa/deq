# Section 7.4 -- a pine shelf (E = 1.24e6 psi, white pine at 12% moisture, from the
# data sources) of span L, width b, thickness h, loaded with books (illustrative):
# deflection of a simply supported and of a cantilever shelf; then the Euler load
# of a pine dowel, compared with its crushing load (4,800 psi along the grain).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
psi = 6894.757                                   # pascals in one psi
E, Fc = 1.24e6 * psi, 4800 * psi
L, b, h = 1.2, 0.25, 0.02                        # metres (illustrative shelf)
w = 25 * 9.81                                    # books: 25 kg per metre
I = b * h**3 / 12
print(f"E = {E / 1e9:.2f} GPa, I = {I:.3e} m^4, EI = {E * I:.0f} N m^2")
x = np.linspace(0, L, 241)
u_ss = w / (24 * E * I) * (x**4 - 2 * L * x**3 + L**3 * x)      # (7.4.3)
u_cl = w / (24 * E * I) * x**2 * (6 * L**2 - 4 * L * x + x**2)  # clamped-free
print(f"simply supported: largest sag {1000 * u_ss.max():.2f} mm "
      f"(5wL^4/384EI = {1000 * 5 * w * L**4 / (384 * E * I):.2f} mm)")
print(f"cantilever: tip sag {1000 * u_cl[-1]:.2f} mm (wL^4/8EI)")
M = w * L**2 / 8
print(f"largest bending stress {M * (h / 2) / I / 1e6:.2f} MPa "
      f"(white pine breaks in bending near {8600 * psi / 1e6:.0f} MPa)")
np.savetxt(DATA / "shelf.csv", np.c_[x, 1000 * u_ss, 1000 * u_cl],
           delimiter=",", header="x,ss,cl", comments="", fmt="%.5f")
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
