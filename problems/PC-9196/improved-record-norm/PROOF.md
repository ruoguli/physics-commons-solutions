# Proof of the improved interval-average coefficient

Accepted Physics Commons solution [#5375](https://github.com/OpenRSI-Foundation/physics-commons/issues/5375)
proves, for `|lambda| <= 1/32`, the uniform time-average bound

`|T^{-1} integral_s^{s+T} m_lambda(t) dt| <= 1/4 + 2 ||F||_infty / T`,

where `F` is the antisymmetric 55-by-55 matrix in its exact local
certificate.  Its proof bounds `||F||_infty` by the maximum absolute row sum,
`68387/31250 = 2.188384`.

## Exact spectral-norm certificate

The `F i j z` entries of `certificate.txt` match the matrix certificate in
#5375 (source SHA-256
`992afcb4a6bb73a3e81f009ccddcf884f0ae2b783c0cd348ef6d30a72cf99fc4`); CRLF
line endings were normalized to LF for this repository. The entries specify
the antisymmetric matrix `F=Z/10^6`, with integer matrix `Z`. The verifier pins
the normalized file's SHA-256.

Set `K=984000` and `Q=K^2 I-Z^T Z`. The checker constructs `Q` using integer
arithmetic and performs fraction-free Bareiss elimination. Each of the 55
leading principal minors is positive. By Sylvester's criterion, `Q` is
positive definite, so every eigenvalue of `Z^T Z` is strictly below `K^2`.
Consequently

`||F||_2 = ||Z||_2/10^6 < 984000/10^6 = 123/125`.

The matrix spectral norm is bounded by the induced infinity norm, so this
strict spectral estimate can replace the row-sum estimate wherever #5375 uses
`||F||`. The only such use in the interval-average estimate is the pair of
endpoint terms from integrating the commutator inequality; together they cost
at most `2||F||_2/T`. Thus

`|T^{-1} integral_s^{s+T} m_lambda(t) dt| <= 1/4 + 246/(125 T)`

for all `|lambda|<=1/32`, `T>0`, and `s>=0`. The coefficient improves from
`68387/15625=4.376768` to `246/125=1.968`. All other steps and assumptions of
#5375 are unchanged. This does not settle the late-time persistence versus
convergence question.

## Reproduction

From this directory, run `python3 -I -B check_norm.py`. The program verifies the
certificate hash and positivity of all 55 leading principal minors with exact
integer operations; it uses only the Python standard library.
