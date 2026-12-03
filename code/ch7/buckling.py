# Section 7.4: the eigenvalues of u'' + lambda u = 0, u(0) = u(1) = 0, computed
# from a finite-difference matrix, against the exact values (n pi)^2.
import numpy as np

for N in (10, 50, 200):                       # interior points, h = 1/(N+1)
    h = 1 / (N + 1)
    A = (2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)) / h**2
    lam, vec = np.linalg.eigh(A)              # A is symmetric: real eigenvalues
    exact = (np.pi * np.arange(1, 5))**2
    print(f"N = {N:3d}:", np.round(lam[:4], 3), " relative errors",
          np.round(lam[:4] / exact - 1, 5))
x = np.arange(1, N + 1) * h                   # the first eigenvector, N = 200
v = vec[:, 0] / vec[:, 0].max()
gap = np.abs(v - np.sin(np.pi * x)).max()
print(f"first eigenvector against sin(pi x): largest gap {gap:.1e}")
