# Figures 1.2.1 and 1.2.2 -- members of the family y = 1/(x + c) of y' = -y^2.
# Each column is one member; "nan" breaks the curve at its vertical asymptote x = -c.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)

C_VALUES = [-2, 0, 2]                  # change these to draw other members
YMAX = 4.6                             # clip the curves near the asymptote

x = np.linspace(-4, 4, 801)
cols = []
for c in C_VALUES:
    with np.errstate(divide="ignore"):
        y = 1 / (x + c)
    y[np.abs(y) > YMAX] = np.nan       # break the line instead of joining branches
    cols.append(y)

header = "x," + ",".join(f"c{c}".replace("-", "m") for c in C_VALUES)
np.savetxt(DATA / "minus_y2_family.csv", np.c_[x, *cols], delimiter=",",
           header=header, comments="", fmt="%.5f")
print(header)

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, ["minus_y2_family.csv"])
