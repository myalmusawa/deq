# Euler's method turns x' = x(1 - x) into the difference equation
# x_{n+1} = x_n + h x_n (1 - x_n).  For small h it follows the S-curve;
# for large h it does things the differential equation never does.
for h in (0.5, 2.3, 2.5, 2.8):
    x = 0.1
    for n in range(500):                  # let the iterates settle
        x = x + h * x * (1 - x)
    last = []
    for n in range(8):                    # then record eight more
        x = x + h * x * (1 - x)
        last.append(f"{x:.3f}")
    print(f"h = {h}:  " + "  ".join(last))
