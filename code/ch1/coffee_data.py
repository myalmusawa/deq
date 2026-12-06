# Table 1.1.1 and Figure 1.1.2 -- REAL readings of a cooling cup of coffee.
# Source: "Project 1: Measuring Temperature & Newton's Law of Cooling -- Coffee Experiment Data",
# course data sheet, https://server.math.umanitoba.ca/~coopers5/pastcourses_unl_materials/project1_coffee_data.pdf
# The readings below are copied exactly as published (whole degrees Fahrenheit, room 71 F), so the book
# keeps its own copy if the link disappears. We convert to Celsius.
# To use your own (or your students') readings instead: fill MY_t, MY_T (Celsius) and MY_Ta.
import numpy as np
from pathlib import Path

MY_t, MY_T, MY_Ta = [], [], None

t_min = [0, 1, 2, 3, 8, 13, 18, 23, 28, 33, 38, 43, 48]
T_far = [186, 179, 175, 171, 156, 144, 135, 127, 120, 116, 111, 107, 104]
Ta_far = 71

DATA = Path(__file__).resolve().parents[2] / "data" / "ch1"
DATA.mkdir(parents=True, exist_ok=True)
c = lambda f: (np.asarray(f, float) - 32) * 5 / 9
if MY_t:
    t, T, Ta = np.array(MY_t, float), np.array(MY_T, float), float(MY_Ta)
else:
    t, T, Ta = np.array(t_min, float), np.round(c(T_far), 1), round(float(c(Ta_far)), 1)

(DATA / "coffee_room.txt").write_text(f"{Ta:g}\n")
np.savetxt(DATA / "coffee_readings.csv", np.c_[t, T], delimiter=",",
           header="t,T", comments="", fmt="%g")
row = " & ".join
(DATA / "coffee_table.tex").write_text(
    r"$t$ & " + row(f"{a:g}" for a in t) + r"\\\hline" + "\n" +
    r"$T$ & " + row(f"{a:.1f}" for a in T) + r"\\\hline" + "\n")
rate = np.diff(T) / np.diff(t)
gap = (T[:-1] + T[1:]) / 2 - Ta
ratio = rate / gap
meta = {"coffeeTa": f"{Ta:g}", "coffeeN": f"{len(t)}", "coffeeTend": f"{t[-1]:g}",
        "coffeeTfirst": f"{T[0]:.1f}", "coffeeTsecond": f"{T[1]:.1f}",
        "coffeeTpenult": f"{T[-2]:.1f}", "coffeeTlast": f"{T[-1]:.1f}",
        "coffeeGapFirst": f"{gap[0]:.0f}", "coffeeGapLast": f"{gap[-1]:.0f}",
        "coffeeK": f"{-ratio.mean():.3f}", "coffeeRatioHot": f"{-ratio[1:4].mean():.3f}",
        "coffeeRatioCold": f"{-ratio[-4:].mean():.3f}", "coffeeRatioFirst": f"{-ratio[0]:.3f}",
        "coffeeRateFirst": f"{-rate[0]:.1f}", "coffeeRateLast": f"{-rate[-1]:.2f}",
        "coffeeReal": "0" if MY_t else "1"}
(DATA / "coffee_meta.tex").write_text("".join(rf"\def\{a}{{{b}}}" + "\n" for a, b in meta.items()))
print(np.c_[t, T]); print(meta)

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("1.1.2", size=(6.4, 4))
ax.axhline(Ta, ls="--", color=ORANGE, lw=1.5)
ax.text(50, Ta + 0.8, f"room temperature $T_a={Ta:g}$", color=ORANGE, ha="right", va="bottom")
ax.plot(t, T, color=COFFEE, lw=0.8, alpha=0.45)
ax.plot(t, T, "o", color=COFFEE, ms=4.5)
ax.set(xlim=(0, 50.5), ylim=(15, 95), xticks=range(0, 51, 5), yticks=range(20, 91, 10),
       xlabel="time $t$ (min)", ylabel="temperature $T$ (°C)")
left(ax, grid=True)
show(fig)
