from scipy.optimize import brentq
print(brentq(lambda x: np.exp(-x) - x**2, 0, 1))   # 0.70346..., Example 3.3.2
