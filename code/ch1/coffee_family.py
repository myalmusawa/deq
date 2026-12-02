# Figure 1.2.4 -- members of the family T = Ta + C exp(-k t) of Newton's law of cooling.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

Ta, k = 24.0, 0.09                     # room temperature, rate (1/min)
C_VALUES = [64, 40, 16, 0, -10, -19]   # 64: our cup (88 C), -19: juice from the fridge (5 C)

t = np.linspace(0, 30, 121)
cols = [Ta + C * np.exp(-k * t) for C in C_VALUES]

header = "t," + ",".join(f"C{C}".replace("-", "m") for C in C_VALUES)
np.savetxt(DATA / "coffee_family.csv", np.c_[t, *cols], delimiter=",",
           header=header, comments="", fmt="%.4f")
print(header)

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["coffee_family.csv"])
