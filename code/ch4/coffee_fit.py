# Newton's law fitted to the coffee readings of Section 1.1, in two ways
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

DATA = Path(__file__).resolve().parents[2] / "data"   # the book's data folder
d = pd.read_csv(DATA / "ch1/coffee_readings.csv")
t, T = d.t.to_numpy(), d["T"].to_numpy()        # minutes, degrees C


def newton(t, Ta, T0, k):                        # T = Ta + (T0 - Ta) e^(-kt)
    return Ta + (T0 - Ta) * np.exp(-k * t)


fits = {"Ta free  ": (newton, [22, 85, 0.03]),
        "Ta = 21.7": (lambda t, T0, k: newton(t, 21.7, T0, k), [85, 0.03])}
for name, (f, p0) in fits.items():
    p, cov = curve_fit(f, t, T, p0=p0)
    err = np.sqrt(np.diag(cov))                  # standard errors
    res = T - f(t, *p)                           # residuals
    print(name, "  ".join(f"{v:.4g} +- {e:.2g}" for v, e in zip(p, err)))
    print(f"   rms {np.sqrt(np.mean(res**2)):.2f}   signs",
          "".join("+" if r > 0 else "-" for r in res),
          f"  T(120) = {f(120, *p):.1f}")
    plt.plot(t, res, "o-", label=name)           # the residuals, drawn

plt.axhline(0, color="k", lw=0.8)
plt.xlabel("t (min)"); plt.ylabel("residual (C)"); plt.legend(); plt.show()
