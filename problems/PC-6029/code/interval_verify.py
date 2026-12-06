"""Check the cubic kernel and its full Hartree response by Arb quadrature."""

import importlib.metadata
import json
import platform
from pathlib import Path

from flint import arb, ctx

from rigorous_kernels import Gas, ball_record, real_record


ROOT = Path(__file__).resolve().parents[1]
CONTOUR_CUTOFF = 18
REAL_CUTOFF = 24
TOLERANCE = "1e-25"
KINDS = ("L", "Lminus", "Lo", "L2", "Yin", "Yout", "Z")
RATES = ("0.06", "0.03", "0.015", "0.0075", "0.00375", "0.001875", "0.0009375")
BASE = dict(k="1.1", omega="1.3", T="0.8", mu="1", m="1", spin="2", coulomb="0.35")
CASES = {
    "positive_frequency": BASE,
    "negative_frequency": BASE | {"omega": "-1.3"},
    "zero_frequency": BASE | {"omega": "0"},
    "larger_mass_and_spin": BASE | dict(omega="0.7", k="0.9", T="1.1", mu="0.8",
                                         m="1.7", spin="4"),
    "lower_temperature": BASE | dict(omega="-0.55", k="1.4", T="0.35", mu="1.2",
                                    m="0.6", spin="1"),
}


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def compact(x):
    return real_record(x.upper())


def record_integral(result):
    value, tail, finite = result
    return {
        "integral": ball_record(value),
        "tail_abs_upper": real_record(tail),
        "finite_quadrature_radius": {
            "real": real_record(finite.real.rad()),
            "imag": real_record(finite.imag.rad()),
        },
    }


def epsilons(gas, kernels):
    factors = {name: 1 - gas.v * kernels[name] for name in ("L", "Lminus", "Lo")}
    factors["L2"] = 1 - gas.v * kernels["L2"] / 4
    for name, factor in factors.items():
        require(factor.is_finite() and abs(factor) > 0, f"Dielectric bound failed for {name}")
    return factors


def screened(gas, kernels, factors):
    cascade = kernels["Yout"] * (gas.v / 4) * kernels["Yin"] / factors["L2"]
    prefactor = 1 / (16 * factors["Lo"] * factors["L"] ** 2 * factors["Lminus"])
    return prefactor * (kernels["Z"] + cascade), cascade, prefactor


def run_case(name, parameters):
    gas = Gas(**parameters)
    power = 1 if gas.omega == 0 else 2
    c2, c1 = gas.ideal_coefficients()
    leading = c2 if power == 2 else c1
    require(abs(leading) > 0, f"Leading coefficient failed for {name}")
    if gas.omega > 0:
        require(c2.imag > 0, f"Wrong absorption sign for {name}")
    elif gas.omega < 0:
        require(c2.imag < 0, f"Wrong absorption sign for {name}")
    else:
        require(c1 > 0, f"Wrong static sign for {name}")

    boundary = gas.integral("L", 0, R=CONTOUR_CUTOFF, tolerance=TOLERANCE, contour=True)
    eps0 = 1 - gas.v * boundary[0]
    require(abs(eps0) > 0, f"Boundary dielectric enclosure includes zero for {name}")
    require((boundary[0].imag + c2.imag).contains(0),
            f"Boundary absorption and ideal residue disagree for {name}")
    hartree_residue = leading / (16 * eps0 ** 3 * eps0.conjugate())

    rows = []
    for rate in RATES:
        eta = arb(rate)
        real_axis = {
            kind: gas.integral(kind, eta, R=REAL_CUTOFF, tolerance=TOLERANCE)
            for kind in KINDS
        }
        displaced = {
            kind: gas.integral(kind, eta, R=CONTOUR_CUTOFF,
                               tolerance=TOLERANCE, contour=True)
            for kind in KINDS if kind != "Lminus"
        }
        real = {kind: result[0] for kind, result in real_axis.items()}
        shift = {kind: result[0] for kind, result in displaced.items()}
        shift["Lminus"] = shift["L"].conjugate()
        for kind in KINDS:
            require(real[kind].overlaps(shift[kind]), f"Contours disagree for {name}/{rate}/{kind}")
        require(real["L"].conjugate().overlaps(real["Lminus"]),
                f"Negative-frequency factor disagrees for {name}/{rate}")

        factors = epsilons(gas, real)
        chi, cascade, prefactor = screened(gas, real, factors)
        shifted_chi, _, _ = screened(gas, shift, epsilons(gas, shift))
        require(chi.overlaps(shifted_chi), f"Screened enclosures disagree for {name}/{rate}")
        scale = eta ** power
        ideal_ratio = scale * real["Z"] / leading
        full_ratio = scale * chi / hartree_residue
        for quantity in (ideal_ratio, full_ratio):
            require(quantity.real.rad() < arb("1e-15") and quantity.imag.rad() < arb("1e-15"),
                    f"Scaled interval too wide for {name}/{rate}")
        bounded_remainder = shift["Z"] - c2 / eta ** 2 - c1 / eta
        cascade_ratio = abs(scale * cascade * prefactor / hartree_residue)
        rows.append({
            "eta": rate,
            "real_axis": {k: record_integral(v) for k, v in real_axis.items()},
            "displaced": {k: record_integral(v) for k, v in displaced.items()},
            "epsilon": {k: ball_record(v) for k, v in factors.items()},
            "epsilon_abs_lower": {k: real_record(abs(v).lower()) for k, v in factors.items()},
            "screened_cascade": ball_record(cascade),
            "chi": ball_record(chi),
            "chi_displaced": ball_record(shifted_chi),
            "ideal_scaled_ratio": ball_record(ideal_ratio),
            "hartree_scaled_ratio": ball_record(full_ratio),
            "ideal_relative_error_upper": compact(abs(ideal_ratio - 1)),
            "hartree_relative_error_upper": compact(abs(full_ratio - 1)),
            "normalized_cascade_abs_upper": compact(cascade_ratio),
            "ideal_after_two_pole_subtractions": ball_record(bounded_remainder),
        })
        if rate == RATES[-1]:
            require(abs(ideal_ratio - 1) < arb("0.015"), f"Ideal pole check failed for {name}")
            require(abs(full_ratio - 1) < arb("0.025"), f"Full Hartree pole check failed for {name}")
            require(cascade_ratio < arb("0.003"), f"Cascade still too large for {name}")
            print(f"{name} eta={rate}  ideal error <= {abs(ideal_ratio - 1).upper().str(7)}"
                  f"  Hartree error <= {abs(full_ratio - 1).upper().str(7)}"
                  f"  cascade <= {cascade_ratio.upper().str(7)}", flush=True)

    return {
        "name": name, "parameters": parameters, "scale_power": power,
        "ideal_c2": ball_record(c2), "ideal_c1": real_record(c1),
        "boundary_L": record_integral(boundary), "boundary_epsilon": ball_record(eps0),
        "hartree_residue": ball_record(hartree_residue),
        "momentum_displacement": real_record(gas.height), "rows": rows,
    }


def main():
    ctx.prec = 192
    cases = [run_case(name, parameters) for name, parameters in CASES.items()]
    result = {
        "precision_bits": ctx.prec,
        "platform": platform.platform(),
        "python": platform.python_version(),
        "python_flint": importlib.metadata.version("python-flint"),
        "real_cutoff": REAL_CUTOFF,
        "displaced_cutoff": CONTOUR_CUTOFF,
        "quadrature_tolerance_goal": TOLERANCE,
        "method": "Arb/Petras quadrature, two contours, analytic Gaussian tail on each",
        "interval_encoding": "lower_dyadic and upper_dyadic are [mantissa, binary exponent]",
        "cases": cases,
    }
    output = ROOT / "results" / "v2" / "interval_verify.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"PASS: {len(cases)} parameter sets, {len(RATES)} rates each, two contours")


if __name__ == "__main__":
    main()
