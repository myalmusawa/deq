# Figure 5.3.3 -- the phase portrait of the pendulum, theta'' + (g/L) sin(theta) = 0,
# as the system theta' = w, w' = -(g/L) sin(theta), with g = 9.81 m/s^2 and a
# pendulum 1 m long (illustrative), for -2 pi <= theta <= 2 pi.
# Oscillations (closed curves), rotations (wavy curves) and the separatrix
# w = +-2 sqrt(g/L) |cos(theta/2)| that divides them.
import numpy as np
from pathlib import Path
from scipy.integrate import solve_ivp

DATA = Path(__file__).resolve().parents[2] / "data" / "ch5"
DATA.mkdir(parents=True, exist_ok=True)

q = 9.81 / 1.0                              # g/L in 1/s^2


def pendulum(t, u):
    return [u[1], -q * np.sin(u[0])]


def energy(th, w):
    return 0.5 * w**2 - q * np.cos(th)


# 1) the field: arrows 0.3 cm long on a panel 10 cm wide (4 pi) and 5.6 cm high (18)
p = 10 / (4 * np.pi), 5.6 / 18
th, w = np.meshgrid(np.linspace(-2 * np.pi, 2 * np.pi, 17), np.linspace(-8, 8, 9))
f, g = pendulum(0, [th, w])
n = np.hypot(f * p[0], g * p[1])
n[n == 0] = 1
du, dw = 0.3 * f / n, 0.3 * g / n                # 0.3 cm on the page
np.savetxt(DATA / "pend_field.csv",
           np.c_[(th - du / 2).ravel(), (w - dw / 2).ravel(), du.ravel(), dw.ravel()],
           delimiter=",", header="th,w,u,v", comments="", fmt="%.5f")

# 2) the separatrix, energy g/L: it passes through the saddles (-pi, 0) and (pi, 0)
s = np.linspace(-2 * np.pi, 2 * np.pi, 1201)
top = 2 * np.sqrt(q) * abs(np.cos(s / 2))
np.savetxt(DATA / "pend_sep.csv", np.c_[s, top, -top], delimiter=",",
           header="th,up,down", comments="", fmt="%.5f")
print(f"saddles at theta = -pi and pi; separatrix energy g/L = {q:.2f}")
print(f"least speed at the bottom to go over the top: 2 sqrt(g/L) = {2 * np.sqrt(q):.2f} rad/s")

# 3) oscillations: start at the bottom, theta = 0, with speed w0; one full period
turn = lambda t, u: u[1]                    # w = 0: the pendulum turns back
turn.direction = -1                         # (w goes from + to -)
osc = []
print(f"small swings: period 2 pi / sqrt(g/L) = {2 * np.pi / np.sqrt(q):.3f} s")
for w0 in (2.0, 4.0, 5.5, 6.2):
    r = solve_ivp(pendulum, (0, 30), [0, w0], events=turn, rtol=1e-11, atol=1e-12,
                  dense_output=True)
    T = 4 * r.t_events[0][0]                # a quarter period to the turning point
    tt = np.linspace(0, T, 801)
    osc += list(r.sol(tt))
    amp = np.degrees(r.y_events[0][0][0])
    print(f"w0 = {w0:.1f} rad/s: swings to {amp:5.1f} degrees, period {T:.3f} s")
np.savetxt(DATA / "pend_osc.csv", np.column_stack(osc), delimiter=",",
           header="th2,w2,th4,w4,th5,w5,th6,w6", comments="", fmt="%.5f")

# 4) rotations: start at theta = -2 pi with speed w0 > 2 sqrt(g/L); stop at 2 pi
end = lambda t, u: u[0] - 2 * np.pi
end.terminal = True
rot = []
for w0 in (7.0, 8.5):
    r = solve_ivp(pendulum, (0, 10), [-2 * np.pi, w0], events=end, rtol=1e-11,
                  atol=1e-12, max_step=0.005)
    i = np.linspace(0, len(r.t) - 1, 801).astype(int)
    rot += [r.y[0][i], r.y[1][i]]
    print(f"w0 = {w0:.1f} rad/s at the bottom: goes over the top at "
          f"{np.sqrt(2 * (energy(0, w0) - q)):.2f} rad/s, one turn in {r.t[-1] / 2:.3f} s")
np.savetxt(DATA / "pend_rot.csv", np.column_stack(rot), delimiter=",",
           header="th7,w7,th8,w8", comments="", fmt="%.5f")

# The figure as the book draws it, with English labels (see code/deqplot.py).
import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from deqplot import *
fig, ax = figure("5.3.3", size=(9, 5))
field(ax, DATA / "pend_field.csv", color=GRAY)
d = read(DATA / "pend_sep.csv")
ax.plot(d["th"], d["up"], d["th"], d["down"], color=ORANGE, lw=1.8)
o = read(DATA / "pend_osc.csv")
for k in "2456":
    for shift in (-2 * np.pi, 0, 2 * np.pi):
        ax.plot(o[f"th{k}"] + shift, o[f"w{k}"], color=CAR, lw=1.2)
r = read(DATA / "pend_rot.csv")
for k in "78":
    ax.plot(r[f"th{k}"], r[f"w{k}"], -r[f"th{k}"], -r[f"w{k}"], color=TEAL, lw=1.2)
ax.plot([-2 * np.pi, 0, 2 * np.pi], [0, 0, 0], "o", color=INK, ms=4)
ax.plot([-np.pi, np.pi], [0, 0], "o", color=INK, mfc="white", ms=4)
ax.set(xlim=(-2 * np.pi, 2 * np.pi), ylim=(-9, 9), xlabel=r"$\theta$", ylabel=r"$\omega$",
       xticks=np.arange(-2, 3) * np.pi, xticklabels=["-2π", "-π", "0", "π", "2π"])
middle(ax)
show(fig)
