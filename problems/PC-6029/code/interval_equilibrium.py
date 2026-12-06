"""Enclose static continuum coefficients using Hermite divided differences."""

from functools import lru_cache
from itertools import permutations
import json
from pathlib import Path

from flint import acb, arb, ctx

from interval_verify import BASE, ROOT, require
from rigorous_kernels import Gas, ball_record, real_record


def equilibrium_kernel(gas, modes, cutoff, height, tolerance):
    """The integer modes are multiples of k. Integrate along p - i*height."""
    require(1 <= len(modes) <= 3, "The derivative order must be one through three")
    require(0 < height <= gas.height, "Displacement must be in the certified strip")
    chains = []
    for ordering in permutations(modes):
        shifts = [0]
        for mode in ordering:
            shifts.append(shifts[-1] + mode)
        chains.append(tuple(sorted(shifts)))

    def integrand(u, analytic):
        p = u - acb(0, height)

        @lru_cache(maxsize=None)
        def divided_difference(nodes):
            i, j = nodes[0], nodes[-1]
            if i != j:
                gap = (j - i) * gas.k * (2 * p + (j + i) * gas.k) / (2 * gas.m)
                return (divided_difference(nodes[1:]) - divided_difference(nodes[:-1])) / gap

            r = len(nodes) - 1
            momentum = p + i * gas.k
            if r == 0:
                return gas.F(momentum, analytic)
            exponential = ((gas.mu - momentum ** 2 / (2 * gas.m)) / gas.T).exp()
            f = exponential / (1 + exponential)
            if r == 1:
                return -gas.prefactor * f / gas.T
            if r == 2:
                return gas.prefactor * f * (1 - f) / (2 * gas.T ** 2)
            return -gas.prefactor * f * (1 - f) * (1 - 2 * f) / (6 * gas.T ** 3)

        return sum(divided_difference(chain) for chain in chains)

    finite = sum(acb.integral(integrand, left, right, abs_tol=arb(tolerance),
                             rel_tol=arb(tolerance), eval_limit=200_000)
                 for left, right in ((-cutoff, 0), (0, cutoff)))
    distance = cutoff - gas.k * max(abs(node) for chain in chains for node in chain)
    lam = 1 / (2 * gas.m * gas.T)
    tail_exp = (gas.mu / gas.T + lam * (height ** 2 - distance ** 2)).exp()
    require(distance > 0 and tail_exp < arb("1/2"), "Equilibrium tail cutoff too small")
    gap = height * gas.k / gas.m

    # For |w| <= 1/2, bound log(1+w) and the three derivatives divided by r!.
    base_bound = [arb(2), 2 / gas.T, 2 / gas.T ** 2, 2 / gas.T ** 3]

    @lru_cache(maxsize=None)
    def weight(nodes):
        if nodes[0] == nodes[-1]:
            return base_bound[len(nodes) - 1]
        return (weight(nodes[:-1]) + weight(nodes[1:])) / gap

    tail = (sum(weight(chain) for chain in chains) * gas.prefactor * tail_exp
            / (lam * distance)).upper()
    rectangle = finite + acb(arb(0, tail), arb(0, tail))
    require(rectangle.is_finite() and rectangle.imag.contains(0),
            f"Equilibrium integral for {modes} should be real and finite")
    return rectangle.real, tail


def calculate(gas, cutoff, height, tolerance):
    modes = {"L": (1,), "L2": (2,), "L00": (0,), "Yin": (1, 1), "Yout": (2, -1),
             "Y_uniform_input": (1, 0), "Y_uniform_output": (1, -1), "Z_mu": (1, 1, -1)}
    integrals, tails = {}, {}
    for name, momenta in modes.items():
        integrals[name], tails[name] = equilibrium_kernel(gas, momenta, cutoff, height, tolerance)
    i = integrals
    require(i["L00"] < 0, "Ideal compressibility must be positive")
    require(i["Y_uniform_input"].overlaps(i["Y_uniform_output"]), "Static Ward identity failed")
    correction = -2 * i["Y_uniform_input"] * i["Y_uniform_output"] / i["L00"]
    require(correction > 0, "The number constraint increases the ideal cubic derivative here")
    eps = 1 - gas.v * i["L"]
    eps2 = 1 - gas.v / 4 * i["L2"]
    require(eps > 0 and eps2 > 0, "Static dielectrics should be positive")
    cascade = i["Yout"] * (gas.v / 4) / eps2 * i["Yin"]
    chi = (i["Z_mu"] + correction + cascade) / (16 * eps ** 4)
    total = dict(chi=chi, correction=correction, cascade=cascade, epsilon=eps, epsilon2=eps2)
    return integrals | total, tails


def main():
    ctx.prec = 192
    parameters = BASE | {"omega": "0"}
    gas = Gas(**parameters)
    histories = []
    for cutoff, height, tolerance in ((18, gas.height, "1e-25"), (24, gas.height / 2, "1e-28")):
        values, tails = calculate(gas, cutoff, height, tolerance)
        require(values["chi"].rad() < arb("1e-17"), "Equilibrium cubic enclosure too wide")
        if histories:
            for key, old in histories[0][0].items():
                require(old.overlaps(values[key]), f"Equilibrium cutoffs disagree for {key}")
        histories.append((values, tails, cutoff, height, tolerance))
    output = ROOT / "results" / "v2" / "interval_equilibrium.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({
        "parameters": parameters, "precision_bits": ctx.prec,
        "runs": [{"cutoff": cutoff, "height": real_record(height), "tolerance": tolerance,
                  "values": {key: real_record(value) for key, value in values.items()},
                  "tail_abs_upper": {key: real_record(tail) for key, tail in tails.items()}}
                 for values, tails, cutoff, height, tolerance in histories],
    }, indent=2) + "\n")
    print("Fixed-number continuum cubic coefficient", values["chi"].str(22))
    print("Number correction to ideal cubic derivative", values["correction"].str(22))
    print("PASS: two displaced contours and cutoffs enclose the same equilibrium kernels")


if __name__ == "__main__":
    main()
