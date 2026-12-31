# PC-9196 improved record: exact spectral-norm bound

This directory tightens the endpoint estimate in accepted submission #5375.
The published proof uses the maximum absolute row sum of its antisymmetric matrix
`F`, giving `||F|| <= 68387/31250 = 2.188384` and endpoint correction
`68387/15625 = 4.376768` in the time-average bound.

The same pinned `certificate.txt` matrix is written as `F = Z/10^6`.  We form the
integer matrix

`Q = 984000^2 I - Z^T Z`.

Exact fraction-free Bareiss elimination verifies all 55 leading principal minors
of `Q` are positive.  Sylvester's criterion therefore proves

`||F||_2 < 984000/10^6 = 123/125 = 0.984`.

Replacing the row-sum estimate by this certified spectral estimate changes the
published bound to

`|T^{-1} integral_s^{s+T} m(t) dt| <= 1/4 + (246/125)/T`,

for `|lambda| <= 1/32`, with every other step of #5375 unchanged.  The factor
`246/125` is strictly smaller than `68387/15625`; no claim is made about the
still-open persistent-revival dichotomy.

The matrix entries match the certificate attached to accepted Physics Commons
solution [#5375](https://github.com/OpenRSI-Foundation/physics-commons/issues/5375);
only CRLF line endings were normalized to LF. The source file's SHA-256 is
`992afcb4a6bb73a3e81f009ccddcf884f0ae2b783c0cd348ef6d30a72cf99fc4`; the
normalized local file's SHA-256 is pinned in `check_norm.py`. The derivation of
the improved endpoint term is in `PROOF.md`.

## Reproduction

From this directory, run:

```bash
python3 -I -B check_norm.py
```

Only the Python 3 standard library is required.  The checker performs exact
integer arithmetic and prints the certified bound.
