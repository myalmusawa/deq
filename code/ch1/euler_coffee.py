import numpy as np
import matplotlib.pyplot as plt

Ta, k = 24.0, 0.09
f = lambda t, T: -k * (T - Ta)          # right-hand side of T' = f(t, T)
exact = Ta + 64 * np.exp(-k * 10)       # T(10) from the formula

for h in [2, 1, 0.5]:
    t, T = [0.0], [88.0]                # initial condition T(0) = 88
    while t[-1] < 10 - 1e-9:
        T.append(T[-1] + h * f(t[-1], T[-1]))     # one Euler step
        t.append(t[-1] + h)
    print(f"h = {h:<4} T(10) ~ {T[-1]:7.3f}   error = {exact - T[-1]:6.3f}")
    plt.plot(t, T, "o-", ms=3, label=f"Euler, h = {h}")

s = np.linspace(0, 10, 201)
plt.plot(s, Ta + 64 * np.exp(-k * s), "k", label="exact")
plt.xlabel("t (min)"); plt.ylabel("T (C)"); plt.legend(); plt.show()
