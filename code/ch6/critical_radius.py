# Section 6.7: heat lost per metre from a pipe of outer radius r1, with water at
# Ti, through insulation r1 < r < r2 of conductivity k, into air (h, T_air).
import numpy as np
from scipy.integrate import solve_bvp

def Q(r2, r1, k, h, dT=30.0):                  # (6.7.3), watts per metre
    return 2 * np.pi * dT / (np.log(r2 / r1) / k + 1 / (h * r2))

h = 10.0                                        # illustrative, W/(m^2 K)
for name, k in [("foam", 0.039), ("glass wool", 0.036), ("PVC", 0.19)]:
    print(f"{name:10s} k = {k:.3f}: critical radius {1000 * k / h:5.1f} mm")
for r1, t, k in [(0.003, 0.007, 0.039), (0.0075, 0.008, 0.039),
                 (0.0075, 0.003, 0.19)]:
    bare, ins = Q(r1, r1, k, h), Q(r1 + t, r1, k, h)
    print(f"r1 = {1000 * r1:.1f} mm, {1000 * t:.0f} mm with k = {k}: "
          f"{bare:.1f} W bare, {ins:.1f} W insulated ({ins / bare:.2f})")
# (6.7.3) against the boundary value problem r T'' + T' = 0, T(r1) = 60,
# -k T'(r2) = h (T(r2) - 30), for the 3 mm PVC sleeve
r1, r2, k = 0.0075, 0.0105, 0.19
bc = lambda a, b: [a[0] - 60, -k * b[1] - h * (b[0] - 30)]
rhs = lambda r, y: [y[1], -y[1] / r]
sol = solve_bvp(rhs, bc, np.linspace(r1, r2, 5), np.zeros((2, 5)))
print(f"solve_bvp: {-2 * np.pi * r1 * k * sol.sol(r1)[1]:.2f} W per metre, "
      f"outer surface at {sol.sol(r2)[0]:.2f} degrees")
