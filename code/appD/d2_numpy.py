import numpy as np
t = np.linspace(0, 30, 7)           # 7 equally spaced times: 0, 5, ..., 30
T = 24 + 64 * np.exp(-0.09 * t)     # the solution at all of them at once
print(np.round(T, 1))               # [88.  64.8 50.  40.6 34.6 30.7 28.3]
print(np.diff(T) / np.diff(t))      # average rate on each interval
