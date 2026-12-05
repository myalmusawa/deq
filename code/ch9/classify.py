# Section 9.5: the type of the equilibrium of x' = A x (2 x 2) from the trace
# T and the determinant D alone (Theorem 9.5.1), checked against the
# eigenvalues for some matrices of this chapter and for random matrices.
import numpy as np


def kind(A):                           # Theorem 9.5.1
    T, D = np.trace(A), np.linalg.det(A)
    if D < 0:
        return "saddle"
    if D == 0:
        return "zero eigenvalue"
    side = "stable" if T < 0 else "unstable"
    if T * T - 4 * D > 0:
        return side + " node"
    if T * T - 4 * D == 0:
        return side + " star or degenerate node"
    return "centre" if T == 0 else side + " spiral"


def by_eig(A):                         # the same question, by eigenvalues
    l1, l2 = np.linalg.eigvals(A)
    side = "stable" if l1.real < 0 else "unstable"
    if l1.imag != 0:
        return side + " spiral"
    return "saddle" if l1.real * l2.real < 0 else side + " node"


chapter = {"two rooms": [[-2, 1], [1, -2]], "car, c = 2": [[0, 1], [-5, -2]],
           "pendulum at the top": [[0, 1], [9.81, 0]],
           "tilted centre": [[1, -2], [1, -1]],
           "spirals of 3.4": [[1, -1], [1, 1]]}
for name, A in chapter.items():
    print(f"{name:20s} {kind(np.array(A, float))}")
rng = np.random.default_rng(1)
bad = sum(kind(A) != by_eig(A) for A in rng.normal(size=(100000, 2, 2)))
print("random matrices where the two answers differ:", bad)
