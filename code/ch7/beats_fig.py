# Figure 7.2.2 -- the car without damper, x'' + 5x = cos(omega t), from rest:
# (a) beats, omega = 2: x = cos 2t - cos(sqrt5 t) = 2 sin((sqrt5-2)t/2) sin((sqrt5+2)t/2);
# (b) pure resonance, omega = sqrt5: x = t sin(sqrt5 t) / (2 sqrt5).
import numpy as np
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "ch7"
s5 = np.sqrt(5)
t = np.linspace(0, 60, 3001)
beats = np.cos(2 * t) - np.cos(s5 * t)
env = 2 * np.abs(np.sin((s5 - 2) * t / 2))
res = t * np.sin(s5 * t) / (2 * s5)
print(f"beat: envelope period 2 pi/(sqrt5 - 2) = {2 * np.pi / (s5 - 2):.2f} s, "
      f"largest |x| {np.abs(beats).max():.3f}")
print(f"pure resonance: |x| reaches {np.abs(res[t <= 30]).max():.2f} by t = 30")
np.savetxt(DATA / "beats.csv", np.c_[t, beats, env, res], delimiter=",",
           header="t,beats,env,res", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, (a, b) = figure("7.2.2", 1, 2, size=(9, 3.2))
a.plot(t, beats, color=CAR, lw=0.9)
a.plot(t, env, color=GRAY, ls="--", lw=0.8)
a.plot(t, -env, color=GRAY, ls="--", lw=0.8)
a.set(xlabel="t", ylabel="x", title="beats, omega = 2")
b.plot(t[t <= 30], res[t <= 30], color=CAR, lw=0.9)
b.plot(t[t <= 30], t[t <= 30] / (2 * s5), color=GRAY, ls="--", lw=0.8)
b.plot(t[t <= 30], -t[t <= 30] / (2 * s5), color=GRAY, ls="--", lw=0.8)
b.set(xlabel="t", ylabel="x", title="pure resonance, omega = sqrt 5")
left(a); left(b)
show(fig)
