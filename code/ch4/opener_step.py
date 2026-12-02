# Chapter 4 opener -- one response curve, four clocks.
# Every model y' = (y_inf - y) / tau with a constant input follows 1 - e^(-t/tau) of the way;
# only the time scale tau differs (illustrative values from Section 4.1):
#   RC timer 47 s, coffee cup 1/0.09 = 11.1 min, desalination tank 200 min, drug 8 / ln 2 = 11.5 h.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch4"
DATA.mkdir(parents=True, exist_ok=True)
s = np.linspace(0, 5, 251)                       # t / tau
np.savetxt(DATA / "opener_step.csv", np.c_[s, 1 - np.exp(-s)], delimiter=",",
           header="s,y", comments="", fmt="%.5f")
taus = {"RC (s)": 47.0, "cup (min)": 1 / 0.09, "tank (min)": 200.0, "drug (h)": 8 / np.log(2)}
for name, tau in taus.items():
    print(f"{name:11s} tau = {tau:7.2f};  ticks at 0..5 tau:",
          " ".join(f"{m * tau:.1f}" for m in range(6)))
