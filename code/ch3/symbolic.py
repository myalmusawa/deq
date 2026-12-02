# What SymPy does with first-order equations: classify_ode lists the methods
# ("hints") that apply, dsolve tries them, and checkodesol substitutes the answer.
import textwrap
import sympy as sp

x = sp.symbols("x")
y = sp.Function("y")
yp = y(x).diff(x)
print("SymPy version", sp.__version__)

def report(name, eq, hint="default"):
    print(f"--- {name}")
    hints = [h for h in sp.classify_ode(eq, y(x)) if not h.endswith("_Integral")]
    print(textwrap.fill("methods: " + ", ".join(hints), 76,
                        initial_indent="   ", subsequent_indent="            "))
    try:
        sol = sp.dsolve(eq, y(x), hint=hint)
    except Exception as err:                # report the failure, do not hide it
        print("   dsolve failed:", type(err).__name__)
        return
    print("   dsolve :", sol)
    try:
        sols = sol if isinstance(sol, list) else [sol]
        print("   checks :", [sp.checkodesol(eq, s)[0] for s in sols])
    except Exception as err:
        print("   check failed:", type(err).__name__)

report("circles", sp.Eq(yp, (y(x)**2 - x**2) / (2*x*y(x))))
report("erf", sp.Eq(yp - 2*x*y(x), 1))
report("example 3.3.1", sp.Eq(y(x)*sp.exp(x*y(x)) + 2*x
       + (x*sp.exp(x*y(x)) - 2*y(x))*yp, 0), hint="1st_exact")
report("sin(xy)", sp.Eq(yp, sp.sin(x*y(x))))
eq = sp.Eq(yp, x**2 + y(x)**2)
report("x^2 + y^2", eq)
series = sp.dsolve(eq, y(x), hint="1st_power_series", ics={y(0): 0}, n=14)
print("   series :", series)
p = series.rhs.removeO()
print("   series at x = 1, 1.5, 2:",
      [round(float(p.subs(x, v)), 4) for v in (1, 1.5, 2)])
