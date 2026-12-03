# Chapter 8 opener (an original drawing from the formula): equal doses D = 1
# given at t = 0, 1, 2, ... into y' = -k y with k = ln 2 (a half-life between
# doses). By the transform Y(s) = 1/((s + k)(1 - e^{-s})): the sum of decaying
# copies; the peaks approach 1/(1 - e^{-k}) = 2 and the troughs 1.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch8"
DATA.mkdir(parents=True, exist_ok=True)
k = np.log(2)
t = np.linspace(0, 9.999, 10000)
n = np.floor(t) + 1                                  # doses given by time t
y = np.exp(-k * (t - n + 1)) * (1 - np.exp(-k * n)) / (1 - np.exp(-k))
np.savetxt(DATA / "opener_doses.csv", np.c_[t, y], delimiter=",", comments="",
           header="t,y", fmt="%.5f")
peaks = (1 - np.exp(-k * np.arange(1, 11))) / (1 - np.exp(-k))
print("peaks after each dose:", np.round(peaks, 3))
