# Figure 2.4.4 -- Euler iterates for x' = x(1 - x), x(0) = 0.1, with four step lengths,
# plotted against the time t = n h, together with the exact S-curve.
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch2"
DATA.mkdir(parents=True, exist_ok=True)
for h in (0.5, 2.3, 2.5, 2.8):
    x, xs = 0.1, [0.1]
    for n in range(int(40 / h)):
        x = x + h * x * (1 - x)
        xs.append(x)
    t = h * np.arange(len(xs))
    np.savetxt(DATA / f"euler_logistic_{h}.csv", np.c_[t, xs], delimiter=",",
               header="t,x", comments="", fmt="%.5f")
t = np.linspace(0, 40, 400)
np.savetxt(DATA / "logistic_exact.csv", np.c_[t, 1 / (1 + 9 * np.exp(-t))], delimiter=",",
           header="t,x", comments="", fmt="%.5f")

# Preview: run this file yourself to see the data it wrote (the book draws
# the final figure with TikZ). The book's build skips it; see code/deqplot.py.
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import preview
preview(DATA, [
        "euler_logistic_0.5.csv", "euler_logistic_2.3.csv",
        "euler_logistic_2.5.csv", "euler_logistic_2.8.csv",
        "logistic_exact.csv"])
