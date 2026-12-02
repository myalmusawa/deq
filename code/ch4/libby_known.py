# Radiocarbon ages of wood whose age was known in advance (Arnold and Libby 1949)
from pathlib import Path
import numpy as np
import pandas as pd

A0, half = 12.5, 5720            # living wood, counts/min per gram; half-life
tau = half / np.log(2)
DATA = Path(__file__).resolve().parents[2] / "data"   # the book's data folder
d = pd.read_csv(DATA / "ch4/arnold_libby_1949.csv", comment="#")
for s in d.itertuples():
    age = tau * np.log(A0 / s.activity)               # t = tau ln(A0 / A)
    err = tau * s.activity_err / s.activity           # dt = tau dA / A
    z = (age - s.known_age) / np.hypot(err, s.known_err)
    print(f"{s.sample:14s} found {age:5.0f} +- {err:3.0f}   known"
          f" {s.known_age:5d} +- {s.known_err:3d}   off by {z:+.1f} sigma")
