from pathlib import Path
import re

ROW = re.compile(r"^\s*(\d+)\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)\s+\d+\s*$")
EXPECTED = {
    "ca48_low_spec.out": (6.57671, 420, 0.00009),
    "ca48_high_spec.out": (6.57645, 410, 0.00076),
}

for filename, (expected_ex, expected_iterations, expected_residual) in EXPECTED.items():
    text = Path(filename).read_text()
    rows = []
    for line in text.splitlines():
        match = ROW.match(line)
        if match:
            state, energy, excitation, spin, isospin = match.groups()
            if float(spin) == 2.0 and float(isospin) == 4.0:
                rows.append((int(state), float(excitation)))
    assert len(rows) >= 2, (filename, rows)
    state, ex = rows[1]
    assert abs(ex - expected_ex) < 0.000005, (filename, state, ex)
    iterations = re.findall(r"^\s*(\d+)\s+iterations\s*$", text, re.I | re.M)
    assert iterations and int(iterations[-1]) == expected_iterations, (filename, iterations[-3:])
    residuals = re.findall(r"energy convergence\s+([0-9.]+)\s*>?\s*criterion", text, re.I)
    assert abs(expected_residual - float(residuals[-1])) < 1e-8, (filename, residuals[-1:])
    assert float(residuals[-1]) < 0.001, (filename, residuals[-1])
    assert len(rows) >= 2
    print(f"{filename}: PASS second J=2,T=4 state={state} Ex={ex:.5f} MeV; final convergence={residuals[-1]} MeV")
print("PASS second-2+ energies differ by 0.00026 MeV (<0.05 MeV Q1 tolerance)")
