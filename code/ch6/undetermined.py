# Section 6.3: undetermined coefficients with SymPy. Example 6.3.5(b), the car on
# the bumps (Example 6.3.2) split into transient and steady state, and sec t.
import sympy as sp

t = sp.symbols("t", real=True)
y = sp.Function("y")
UC = "nth_linear_constant_coeff_undetermined_coefficients"
eq = sp.Eq(y(t).diff(t, 2) + y(t), t * sp.sin(t))
print("y'' + y = t sin t: ", sp.dsolve(eq, hint=UC))
car = sp.Eq(y(t).diff(t, 2) + 2 * y(t).diff(t) + 5 * y(t), sp.cos(3 * t))
ics = {y(0): 0, y(t).diff(t).subs(t, 0): 0}
x = sp.expand(sp.dsolve(car, hint=UC, ics=ics).rhs)
print("car from rest:", x)
steady = sum(term for term in x.args if not term.has(sp.exp))
print("steady state:", steady, "  amplitude", sp.sqrt(sp.Rational(1, 13)**2
      + sp.Rational(3, 26)**2).evalf(4))
try:
    sp.dsolve(sp.Eq(y(t).diff(t, 2) + y(t), sp.sec(t)), hint=UC)
except ValueError as err:
    print("y'' + y = sec t:", err)
