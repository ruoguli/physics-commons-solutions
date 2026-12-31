# An exact spectral-norm tightening for the PXP time-average bound

## Abstract

Accepted submission #5375 for PC-9196 proves a uniform time-average bound using a
local antisymmetric matrix `F`; its endpoint term uses the maximum absolute row
sum, `68387/15625`.  We retain the published certificate and independently prove
an operator-norm estimate by exact integer arithmetic.  If `F = Z/10^6`, then
`984000^2 I - Z^T Z` is positive definite, certified by all 55 positive Bareiss
principal minors.  Hence `||F||_2 < 123/125`, reducing the endpoint term to
`246/125`.  This improves the quantitative bound by more than a factor of two
while leaving the late-time persistence question open.

## Exact statement

For the same local certificate and all `|lambda| <= 1/32`, the argument of #5375
therefore gives

`|T^{-1} integral_s^{s+T} m(t) dt| <= 1/4 + 246/(125 T)`.

The correction follows because the integrated commutator boundary contributes at
most `2 ||F||_2`.

## Verification

`check_norm.py` reads the public `certificate.txt`, constructs the exact integer
matrix `Q = 984000^2 I - Z^T Z`, and runs fraction-free Bareiss elimination.
All 55 leading principal minors are positive, so Sylvester's criterion proves
`Q` positive definite and the stated spectral bound.  This uses no floating point
arithmetic or external package.

## Scope

This is an improvement of the published record, not a full solution of PC-9196.
It does not establish arbitrarily late large revivals or convergence of the
imbalance.
