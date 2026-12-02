# Slider experiment: the harvested stock in dimensionless form, x' = x(1-x) - eta.
# Drag the slider: the two equilibria approach, merge at eta = 1/4, then vanish.
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

def equilibria(eta):
    d = 1 - 4 * eta                       # discriminant of x^2 - x + eta = 0
    if d < 0:
        return []
    r = np.sqrt(d) / 2
    return [0.5] if r == 0 else [0.5 - r, 0.5 + r]

x = np.linspace(-0.1, 1.1, 300)
fig, ax = plt.subplots(figsize=(3.6, 3.0))
fig.subplots_adjust(bottom=0.33)
curve, = ax.plot(x, x * (1 - x) - 0.2, color="#2E7D5B", lw=1.6)
dots, = ax.plot(equilibria(0.2), [0, 0], "o", color="#8A5A2B")
ax.axhline(0, color="0.4", lw=0.6)
ax.set(xlim=(-0.1, 1.1), ylim=(-0.45, 0.3), xlabel="$x$",
       ylabel=r"$x(1-x)-\eta$")
bar = fig.add_axes([0.22, 0.07, 0.62, 0.05])
slider = Slider(bar, r"$\eta$", 0.0, 0.4, valinit=0.2)

def update(eta):                          # called whenever the slider moves
    curve.set_ydata(x * (1 - x) - eta)
    eq = equilibria(eta)
    dots.set_data(eq, [0] * len(eq))
    fig.canvas.draw_idle()

slider.on_changed(update)

for eta in (0.20, 0.24, 0.25, 0.26):      # quotas 100, 120, 125, 130 tonnes
    eq = ", ".join(f"{e:.3f}" for e in equilibria(eta)) or "none"
    print(f"eta = {eta:.2f}: equilibria {eq}")
out = Path(__file__).resolve().parents[1] / "out" / "ch2"   # code/out/ch2
fig.savefig(out / "harvest_slider.pdf", bbox_inches="tight")
plt.show()
