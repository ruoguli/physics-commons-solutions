"""Independent bounded integer check of the square-zero pairing equations."""
from itertools import product

solutions = []
for a, b, c in product(range(-30, 31), repeat=3):
    if (
        c * (2 * a + 2 * b - c) == 0
        and c * (2 * a - 2 * b - c) == 0
        and a*a + 2*a*b - b*b - 2*a*c - 2*b*c + c*c == 0
    ):
        solutions.append((a, b, c))

print("integer domain: -30 <= a,b,c <= 30")
print("number of simultaneous solutions:", len(solutions))
print("solutions:", solutions)
assert solutions == [(0, 0, 0)]
print("PASS (finite-box QC only; the exact symbolic proof is in solution.md)")
