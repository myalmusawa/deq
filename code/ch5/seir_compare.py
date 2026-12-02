# Enrichment for the case study of Section 5.6: incubation. A newly infected
# person is not infectious at once; a fourth compartment E holds such people
# for 1/sigma days on average. sigma = 0.2 per day is illustrative, like b and g.
import numpy as np
from scipy.integrate import solve_ivp

N, g, b, sigma = 10000, 0.2, 5e-5, 0.2

def sir(t, u):
    S, I = u
    return [-b * S * I, b * S * I - g * I]

def seir(t, u):
    S, E, I = u
    return [-b * S * I, b * S * I - sigma * E, sigma * E - g * I]

t = np.linspace(0, 400, 4001)
for name, f, u0 in [("SIR ", sir, [9990, 10]), ("SEIR", seir, [9990, 0, 10])]:
    s = solve_ivp(f, (0, 400), u0, t_eval=t, rtol=1e-9, atol=1e-8)
    S, I = s.y[0], s.y[-1]                         # I is the last row in both
    k = I.argmax()
    print(f"{name}: peak on day {t[k]:5.1f} with {I[k]:4.0f} ill; "
          f"{N - S[-1]:.0f} infected in all")

# early growth I ~ e^(rt): for SIR r = bN - g; for SEIR r is the positive
# root of (r + sigma)(r + g) = sigma bN
r_sir = b * N - g
r_seir = (-(sigma + g) + np.sqrt((sigma - g)**2 + 4 * sigma * b * N)) / 2
for name, r in [("SIR ", r_sir), ("SEIR", r_seir)]:
    print(f"{name}: early growth rate {r:.3f} per day, doubling every "
          f"{np.log(2) / r:.1f} days")
