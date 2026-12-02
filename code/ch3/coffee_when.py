# When was the coffee poured?  Newton: T = Ta + (Tp - Ta) e^(-k t).  Readings T1,
# T2, dt minutes apart, give the two unknowns: k, and the time tau from pouring
# to the first reading.  How sensitive is tau?  And does the method work on real
# published readings (Section 1.1, room 21.7 C, first reading taken as t = 0)?
from pathlib import Path
import numpy as np

def when(T1, T2, Ta=24.0, Tp=88.0, dt=5.0):
    k = np.log((T1 - Ta) / (T2 - Ta)) / dt
    return k, np.log((Tp - Ta) / (T1 - Ta)) / k

k, tau = when(41, 36)
print(f"k = {k:.4f} per minute; poured {tau:.1f} minutes before the 1st reading")

print("tau when each reading is off by half a degree (rows T1, columns T2):")
for T1 in (40.5, 41.0, 41.5):
    row = "  ".join(f"{when(T1, T2)[1]:5.1f}" for T2 in (35.5, 36, 36.5))
    print(f"  T1 = {T1}: {row}")
rng = np.random.default_rng(1)
e1, e2 = rng.uniform(-0.5, 0.5, (2, 100_000))
lo, hi = np.percentile(when(41 + e1, 36 + e2)[1], [5, 95])
print(f"errors up to 0.5 C: 90% of the answers lie between {lo:.1f} and {hi:.1f}")

# the same method on real readings: does it recover the true elapsed time?
# the readings of Table 1.1.1 in Celsius, written by code/ch1/coffee_data.py
DATA = Path(__file__).resolve().parents[2] / "data"   # the book's data folder
data = np.loadtxt(DATA / "ch1/coffee_readings.csv", delimiter=",", skiprows=1)
t, T = data[:, 0], data[:, 1]
print("real coffee (Section 1.1):  true time -> estimated time")
for a in (3, 8, 13, 18, 23, 28, 33, 38, 43):
    T1, T2 = T[t == a][0], T[t == a + 5][0]
    est = when(T1, T2, Ta=21.7, Tp=T[0])[1]
    print(f"  {a:3.0f} -> {est:5.1f}   (readings {T1}, {T2})")
