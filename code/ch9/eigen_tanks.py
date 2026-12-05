# Section 9.2: eigenvalues and eigenvectors by computer. The three tanks of
# Example 9.2.2 (illustrative values), then the two layers of the lake of
# Example 9.2.5 as the exchange q between them grows.
import numpy as np

A = np.array([[-6, 1, 0], [6, -7, 1], [0, 6, -6]]) / 1000
lam, P = np.linalg.eig(A)              # the columns of P are eigenvectors
lam, P = lam.real, P.real              # (all imaginary parts are 0 here)
k = np.argsort(lam)[::-1]              # the slowest first
lam, P = lam[k], P[:, k]
print("eigenvalues x 1000:", np.round(1000 * lam, 6))
print("eigenvectors, first entry 1:\n", np.round(P / P[0], 6) + 0.0)
c = np.linalg.solve(P, [-2, -2, -2])   # x(0) - 42 along the eigenvectors
print("at t = 600:", np.round(42 + P @ (c * np.exp(lam * 600)), 4))
print("time constants (min):", np.round(-1 / lam))
V, F = 19.4, 1.33                      # million m^3, and million m^3 a day
for q in (0.01, 0.1, 1, 10, 100):
    L = np.array([[-(F + q), F + q], [q, -(F + q)]]) / V
    print(f"q = {q:6.2f}: rates a day", np.round(-np.linalg.eigvals(L).real, 4))
print("one mixed lake:", round(F / (2 * V), 4), "  q -> 0:", round(F / V, 4))
