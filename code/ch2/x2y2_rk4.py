# RK4 for y' = x^2 + y^2, y(0) = 0, an equation with no formula for its solution.
# Halving the step and comparing tells us how many digits we can trust.
def rk4(f, x, y, h):
    k1 = f(x, y)
    k2 = f(x + h / 2, y + h / 2 * k1)
    k3 = f(x + h / 2, y + h / 2 * k2)
    k4 = f(x + h, y + h * k3)
    return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6

f = lambda x, y: x**2 + y**2
for X in (1.0, 1.9):
    previous = None
    for h in (0.1, 0.05, 0.025, 0.0125):
        x, y = 0.0, 0.0
        for _ in range(round(X / h)):
            y, x = rk4(f, x, y, h), x + h
        change = "" if previous is None else f"   change {y - previous:+.1e}"
        print(f"y({X}) with h = {h:<6}: {y:.7f}{change}")
        previous = y
