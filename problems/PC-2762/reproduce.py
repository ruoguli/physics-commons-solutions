"""Exact algebraic QC for the polytope-161 intersection-cubic obstruction."""
import sympy as sp

a, b, c = sp.symbols("a b c", real=True)
t3, t4, t7 = sp.symbols("t3 t4 t7", real=True)
P = 6*t3*t4*t7 + 3*t3**2*t7 - 3*t4**2*t7 - 3*t3*t7**2 - 3*t4*t7**2 + t7**3
pairings = [sp.diff(P, t).subs({t3: a, t4: b, t7: c}) / 3 for t in (t3, t4, t7)]
expected = [c*(2*a + 2*b - c), c*(2*a - 2*b - c), a**2 + 2*a*b - b**2 - 2*a*c - 2*b*c + c**2]
assert [sp.factor(q) for q in pairings] == [sp.factor(q) for q in expected]

# c != 0 forces b=0,c=2a, after which the third equation is a^2=0.
assert sp.factor(expected[2].subs({b: 0, c: 2*a})) == a**2
# c == 0 leaves an irrational ratio for every nonzero rational (a,b).
q = a**2 + 2*a*b - b**2
assert sp.discriminant(q, a) == 8*b**2
x = sp.Symbol("x")
assert set(sp.solve(sp.Eq(x**2 + 2*x - 1, 0))) == {-1-sp.sqrt(2), -1+sp.sqrt(2)}

print("P(t) =", sp.expand(P))
print("(1/3) grad P evaluated at (a,b,c) =")
for q in expected:
    print(" ", sp.factor(q))
print("case c != 0: b=0, c=2a, third equation=a^2=0 => only zero")
print("case c=0: a^2+2ab-b^2=0; rational a/b roots=-1±sqrt(2) => only zero rational class")
print("VERDICT: no nonzero integral square-zero divisor class; this geometry cannot fiber over a curve")
