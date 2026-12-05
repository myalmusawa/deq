# Section 9.4: a repeated eigenvalue is fragile. Three tanks in series
# without recirculation (R = 0) have the eigenvalue -5 (per 1000 min) three
# times and only one eigenvector; a small recirculation R splits it.
import numpy as np


def M(R, F=5.0):                       # 1000 A for the three tanks
    return np.array([[-(F + R), R, 0], [F + R, -(F + 2 * R), R],
                     [0, F + R, -(F + R)]])


lam, P = np.linalg.eig(M(0.0))
lam, P = lam.real, P.real
print("R = 0: eigenvalues", lam)
print("the three eigenvectors (columns):\n", P)
print("det P =", np.linalg.det(P))
for R in (1e-6, 1e-4, 1e-2, 1.0):
    mu = np.sort(np.linalg.eigvals(M(R)).real)
    print(f"R = {R:g}: eigenvalues {np.round(mu, 4)}")
N = M(0.0) + 5 * np.eye(3)             # 1000 (A - lambda I) with R = 0
print("N^2 =\n", N @ N, "\nN^3 =\n", N @ N @ N)
