# PC-011262: exact cold-dispersion asymptotic near 90 degrees

## Result

This is a bounded partial result. It evaluates the exact parallel cold-plasma relation quoted by Yerger et al. (their Eq. 69) in the cyclotron branch that approaches `v_parallel = 0`. It does not evaluate the warm/thermal dispersion relation or nonlinear resonance broadening.

Let

- `u = |v_parallel|/v_the > 0`,
- `K = k_parallel rho_e > 0`, and
- `beta = beta_e`.

Choose the cyclotron harmonic whose sign gives a positive-K resonance for an electron moving opposite to the whistler. With this sign convention the resonance equation is

```
D(K;u) = w(K) + u K - 1 = 0,
```

where the exact cold relation quoted in Eq. 69 is

```
w(K) = K^2/(beta + K^2).
```

Multiplication by `beta + K^2` gives the exact cubic

```
u K^3 + beta u K - beta = 0.                         (1)
```

For `u -> 0+`, write `K = (beta/u)^(1/3) x`. Equation (1) becomes

```
x^3 + beta^(1/3) u^(2/3) x - 1 = 0.
```

Therefore `x -> 1` and

```
K = (beta/u)^(1/3) [1 + o(1)].                        (2)
```

This differs from the low-frequency quadratic approximation, which gives the familiar `K ~ u^(-1)` branch and is outside its own validity range once `K` reaches order `sqrt(beta)`.

The resonance Jacobian is

```
|D'(K)| = u + 2 beta K/(beta + K^2)^2.
```

Using (2), `K^2 >> beta` and `beta/K^3 ~ u`, so

```
|D'(K)| = 3 u [1 + o(1)].                             (3)
```

If the resonant magnetic factor in the quasi-linear integral has a high-K tail `S(K) = A K^(-alpha)`, then the delta-function integral has the asymptotic form

```
nu_QL(u) proportional to S(K(u))/|D'(K(u))|
              = (A/3) beta^(-alpha/3) u^(alpha/3 - 1) [1 + o(1)]. (4)
```

Yerger et al. describe the measured magnetic-energy spectrum at `K >= 1` by `alpha ~= 4` (Section 4.3 and Figure 6). Under that measured-tail assumption,

```
nu_QL(u) proportional to beta^(-4/3) u^(1/3) -> 0.   (5)
```

Thus the full cold relation softens the low-velocity singularity but does not by itself produce a finite scattering floor at exact 90 degrees for the measured `K^-4` tail. It cannot alone establish the required marginal rate `nu/Omega_e ~ beta rho_e/L_T` across the gap.

The exponent depends on the high-K tail. If one instead uses the fitted `n=-1` weight in Yerger's Eq. (64d), whose tail is approximately `K^-3`, (4) gives a constant limiting rate. That is a conditional statement about that model tail; it is not a finite-K resonance at `u=0`, and the source describes the measured high-K spectrum as approximately `K^-4` and noisy. A physical floor therefore still requires a thermal dispersion calculation, finite resonance width, trapping/overlap, or another non-QL process.

## Distinguishing the empirical 0.23 rescaling

PC-14710/#8673 calls its implementation “cold-plasma Eq. 69” but uses

```
w_c(K) = (alpha_w K^2/beta)/(1 + K^2/beta),  alpha_w = 0.23,
```

as seen in its pinned `ce_operator_solver.py` lines 404-405 and 266-270. This is the measured low-K phase-speed coefficient from Yerger Eq. (27), inserted into the Eq. (69) denominator. It is not the unscaled Eq. (69) written in Yerger Eq. (69), whose high-K limit is `w -> 1`.

For any fixed `c < 1`, use `w_c = c K^2/(beta+K^2)`. As `u -> 0`, the resonance equation gives

```
K ~ (1-c)/u,    |D'| ~ u,
nu_QL ~ A (1-c)^(-alpha) u^(alpha-1).                  (6)
```

For `alpha=4` this is `u^3`, the scaling produced by the rescaled implementation. The exact Eq. (69) instead gives (2) and (5). This distinction is material to the open problem's high-K entry point.

## Independent numerical check

`verify_asymptotic.py` solves the resonance equation by monotone bisection and checks the cubic residual, the Jacobian ratio, and fitted exponents. With `beta=100`:

- exact Eq. (69), `u=1e-7`: `K=999.966666667`, `K/(beta/u)^(1/3)=0.999966667`, `|D'|/u=2.99980001`, cubic residual `1.35e-10`;
- exact Eq. (69), `alpha=4`: endpoint fitted exponent `0.3434`, approaching `1/3` as `u` decreases;
- `c=0.23` rescaled model, `alpha=4`: endpoint fitted exponent `2.99997`, approaching `3`.

The numerical output is saved in `verify_output.txt`; no external package is required.

## Scope and unresolved points

- This does not calculate the thermally corrected Vlasov-Maxwell dispersion relation requested by the card's entry point.
- It assumes a parallel cyclotron branch and a scalar high-K spectral power law; obliquity, polarization, Bessel factors, and finite amplitude broadening can alter the prefactor and possibly the relevant tail.
- It proves only that the exact cold relation changes the resonance scaling and, with the measured `K^-4` tail, still leaves `nu_QL -> 0` as `u -> 0+`.
- It does not claim a complete mechanism for the finite Fokker-Planck scattering observed in the PIC runs.
