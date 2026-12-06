"""Enclose the collinear continuum response with Arb and analytic tails."""

from flint import acb, arb


class Gas:
    """The single-spin occupation is Fermi-Dirac, with the stated spin weight."""

    # (Maximum momentum shift in units of k, total weight of occurrences of
    # F, number of linear divisors after factoring out constants).
    tail_schema = {
        "L": (1, 2, 1),
        "Lminus": (1, 2, 1),
        "Lo": (1, 2, 1),
        "L2": (2, 2, 1),
        "Yin": (2, 4, 2),
        "Yout": (2, 8, 2),
        "Z": (2, 24, 3),
    }

    def __init__(self, *, k, omega, T, mu, m, spin, coulomb):
        self.k = arb(k)
        self.omega = arb(omega)
        self.T = arb(T)
        self.mu = arb(mu)
        self.m = arb(m)
        self.spin = arb(spin)
        if not (self.k > 0 and self.T > 0 and self.m > 0 and self.spin > 0):
            raise ValueError("Require k, T, m and spin to be positive")
        self.coulomb = arb(coulomb)  # e^2
        if not self.coulomb >= 0:
            raise ValueError("Require a repulsive Coulomb coefficient")

        self.prefactor = self.spin * self.m * self.T / (4 * arb.pi() ** 2)
        self.b = self.m / self.k
        self.a = self.k ** 2 / self.m
        self.pstar = self.b * self.omega - self.k / 2
        self.v = 4 * arb.pi() * self.coulomb / self.k ** 2

        # Choose an exact dyadic displacement within the analytic strip (P3).
        p0 = (2 * self.m * (abs(self.mu) + 2 * self.T)).sqrt()
        self.height = arb(1)
        while not (self.height < (self.m * self.T).sqrt()
                   and 4 * p0 * self.height < arb.pi() * self.m * self.T):
            self.height /= 2
        self.delta = self.height / self.b

    def F(self, p, analytic=False):
        exp_arg = (self.mu - p * p / (2 * self.m)) / self.T
        return self.prefactor * (1 + exp_arg.exp()).log(analytic=analytic)

    def d(self, p, analytic=False):
        return self.F(p, analytic) - self.F(p + self.k, analytic)

    def integrand(self, kind, p, eta, analytic=False):
        """Evaluate (P4), (P7), (P9) in the momentum coordinate."""
        x = self.omega - p / self.b - self.a / 2
        a, ie = self.a, acb(0, eta)
        if kind == "Lminus":
            return self.d(p - self.k, analytic) / (x + a - ie)
        d = self.d(p, analytic)
        if kind == "L":
            return d / (x + ie)
        if kind == "Lo":
            return d / (x + 3 * ie)
        dp = self.d(p + self.k, analytic)
        if kind == "L2":
            return (d + dp) / (2 * (x - a / 2 + ie))
        u = (d / (x + ie) - dp / (x - a + ie)) / (x - a / 2 + ie)
        if kind == "Yin":
            return u
        dm = self.d(p - self.k, analytic)
        if kind == "Yout":
            return (
                dm / (x + a - ie) - dp / (x - a - ie)
                + (d + dp) / (2 * (x - a / 2 + ie))
                - (dm + d) / (2 * (x + a / 2 + ie))
            ) / (x + 3 * ie)
        if kind == "Z":
            s = d / ((x - ie) * (x + ie))
            sm = dm / ((x + a - ie) * (x + a + ie))
            sp = dp / ((x - a - ie) * (x - a + ie))
            um = (dm / (x + a + ie) - d / (x + ie)) / (x + a / 2 + ie)
            return (2 * (sm - 2 * s + sp) + u - um) / (x + 3 * ie)
        raise ValueError(f"Unknown kernel {kind}")

    def tail(self, kind, R, eta, contour):
        shifts, weight, order = self.tail_schema[kind]
        distance = R - shifts * self.k
        if not distance > 0:
            raise ValueError("Cutoff must exceed the largest momentum shift")
        lam = 1 / (2 * self.m * self.T)
        exponent = self.mu / self.T - lam * distance ** 2
        gap = eta
        multiplier = 1
        if contour:
            exponent += lam * self.height ** 2
            if not exponent.exp() < arb("1/2"):
                raise ValueError("Increase cutoff to bound the complex logarithm tail")
            gap = self.delta - eta
            multiplier = 2
        if not gap > 0:
            raise ValueError("Integration line meets or lacks separation from a pole")
        return (multiplier * weight * self.prefactor * exponent.exp()
                / (lam * distance * gap ** order)).upper()

    def integral(self, kind, eta, *, R, tolerance, contour=False):
        """Return (whole-line ball, tail upper bound, finite-interval ball)."""
        eta = arb(eta)
        if not isinstance(R, int) or R <= 0:
            raise ValueError("Use a positive exact integer cutoff")
        if not eta >= 0 or (not contour and not eta > 0):
            raise ValueError("Positive switching rate required on the real line")
        if contour and (kind == "Lminus" or not eta < self.delta
                        or (eta == 0 and kind in ("Z", "Yout"))):
            raise ValueError("Contour condition or kernel unsupported")

        tail = self.tail(kind, R, eta, contour)
        displacement = acb(0, -self.height) if contour else acb(0)

        def evaluate(u, analytic):
            return self.integrand(kind, u + displacement, eta, analytic)

        tolerance = arb(tolerance)
        finite = sum(
            acb.integral(evaluate, left, right,
                         abs_tol=tolerance, rel_tol=tolerance,
                         eval_limit=200_000, depth_limit=45)
            for left, right in ((-R, 0), (0, R))
        )
        if not finite.is_finite():
            raise ArithmeticError(f"Arb failed to enclose {kind}")
        error_ball = arb(0, tail)
        result = finite + acb(error_ball, error_ball)
        if contour and kind in ("Z", "Yout"):
            population = self.d(acb(self.pstar, -self.b * eta))
            factor = acb(0, arb.pi() * self.b) * population
            if kind == "Z":
                result += factor * (1 / eta ** 2 - 16 / (self.a ** 2 + 16 * eta ** 2))
            else:
                pole_shift = acb(0, 4 * eta)
                result += 2 * factor * (1 / (-self.a + pole_shift)
                                        - 1 / (self.a + pole_shift))
        if not result.is_finite():
            raise ArithmeticError(f"Nonfinite whole-line enclosure for {kind}")
        return result, tail, finite

    def ideal_coefficients(self):
        fleft = 1 / (1 + ((self.pstar ** 2 / (2 * self.m) - self.mu) / self.T).exp())
        pright = self.pstar + self.k
        fright = 1 / (1 + ((pright ** 2 / (2 * self.m) - self.mu) / self.T).exp())
        slope = self.b * self.spin / (4 * arb.pi() ** 2) * (
            self.pstar * fleft - pright * fright
        )
        second = acb(0) if self.omega == 0 else (
            acb(0, arb.pi() * self.b) * self.d(acb(self.pstar))
        )
        first = -arb.pi() * self.b * slope
        return second, first


def real_record(x):
    """Store outward endpoints as exact dyadics and a readable enclosure."""
    x = arb(x)
    if not x.is_finite():
        raise ArithmeticError("Cannot serialize a nonfinite enclosure")
    return {
        "display": x.str(20, more=True),
        "lower_dyadic": [str(part) for part in x.lower().man_exp()],
        "upper_dyadic": [str(part) for part in x.upper().man_exp()],
    }


def ball_record(z):
    z = acb(z)
    return {"real": real_record(z.real), "imag": real_record(z.imag)}
