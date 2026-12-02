# Phase plane of the predator-prey system (5.1.2) with streamplot: the field,
# the nullclines, the equilibrium, and one orbit computed with solve_ivp.
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

a, b, c, d = 1.0, 0.002, 0.5, 0.0005     # illustrative values of Section 5.1

def F(t, u):
    x, y = u
    return [a * x - b * x * y, -c * y + d * x * y]

# 1) the field on a 40 x 40 grid, and stream lines that follow it
x, y = np.meshgrid(np.linspace(1, 3000, 40), np.linspace(1, 1500, 40))
u, v = F(0, [x, y])
fig, ax = plt.subplots(figsize=(4.6, 3.2))
ax.streamplot(x, y, u, v, density=0.8, color="0.65", linewidth=0.6)

# 2) the nullclines x' = 0 (y = a/b) and y' = 0 (x = c/d), and where they meet
ax.axhline(a / b, color="#D9531E", ls="--", lw=1)
ax.axvline(c / d, color="#1C7ED6", ls="--", lw=1)
ax.plot(c / d, a / b, "o", color="k", ms=4)

# 3) one orbit from (800, 300), and H = dx - c ln x + by - a ln y along it
sol = solve_ivp(F, (0, 9.16), [800, 300], rtol=1e-10, atol=1e-8, max_step=0.01)
ax.plot(sol.y[0], sol.y[1], color="#1F6F78", lw=1.8)
X, Y = sol.y
H = d * X - c * np.log(X) + b * Y - a * np.log(Y)
print(f"H at the start {H[0]:.6f}; largest change on the orbit {np.ptp(H):.1e}")
print(f"after t = 9.16 the point is at ({X[-1]:.1f}, {Y[-1]:.1f})")

ax.set(xlim=(0, 3000), ylim=(0, 1500), xlabel="$x$", ylabel="$y$")
out = Path(__file__).resolve().parents[1] / "out" / "ch5"   # code/out/ch5
fig.savefig(out / "pp_stream.pdf", bbox_inches="tight")
