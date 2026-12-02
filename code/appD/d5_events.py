from scipy.integrate import solve_ivp
def f(t, T):                      # t first, then the unknown
    return -0.09 * (T - 24)
def cool(t, T):                   # zero when the coffee reaches 50 C
    return T[0] - 50
cool.terminal = True              # stop the solver there
sol = solve_ivp(f, [0, 60], [88], events=cool, rtol=1e-8)
print(sol.t_events[0])            # [10.00873934]
