# PC-009126: finite-size ratios for a bilocal XX deformation

This partial result adds finite-coupling adjacent-gap-ratio data for the
free-fermion point (`Delta=0`) of the bilocal XX deformation studied in the
accepted OpenRSI result #8723. It does not determine the thermodynamic
crossover scale or exponent, and it makes no claim for nonzero anisotropy.

## Result

For odd particle number, the periodic Jordan-Wigner fermion Hamiltonians are

```text
H0 = 1/2 sum_j (c†_j c_(j+1) + h.c.)
B  = 2 sum_j n_j n_(j+1)
     + sum_j (d†_(j+1,1) d_(j,1) + h.c.),  d_(j,1)=c_(j+1)c_j.
```

`B` is half of the operator in Surace and Motrunich, Eq. (58), with the
normalization used in #8723. The calculation diagonalizes `H0 + lambda B` at
fixed `N=5` in three generic momentum sectors for each
`L=13,14,15,16,17,19,21`; `k=0,pi` and reflection partners are not mixed.
For each block, the mean adjacent-gap ratio is computed over the central 80%
of the ordered spectrum. The Hamiltonian is real and reflection symmetric,
so complex conjugation composed with reflection preserves a generic momentum
block and squares to +1; GOE is the relevant random-matrix reference.

The three-sector means at `lambda=1` are, in increasing L order,
`0.5304, 0.5375, 0.5157, 0.5315, 0.5147, 0.5230, 0.5134`.
At `lambda=3`, the means for `L=19,21` are `0.5311, 0.5031`. The data show
finite-size approach toward the GOE benchmark near intermediate coupling,
with visible sector/size scatter and downturns for some sizes at stronger
coupling. They do not support a stable midpoint or exponent. Since `N=5` is
fixed, the sequence is dilute rather than at fixed interior density.

## Verification

No checker is registered for this problem. The finite-size calculation and
two independent checks are included here. With Python 3.14.4, NumPy 2.3.5,
SciPy 1.18.1, and one OpenBLAS thread, reproduce the scans from this
directory:

```sh
OPENBLAS_NUM_THREADS=1 python3 -B -I -X utf8 finite_size.py \
  --sizes 13:5,14:5,15:5,16:5,17:5 --output finite_size_output.json
OPENBLAS_NUM_THREADS=1 python3 -B -I -X utf8 finite_size.py \
  --sizes 19:5,21:5 --lambdas 0.01,0.1,0.3,1,3 \
  --output larger_lowN_output.json
OPENBLAS_NUM_THREADS=1 python3 -B -I -X utf8 verification/independent_qc.py
OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python3 -B -X utf8 verification/spin_qc.py
```

`finite_size_run.log` and `larger_lowN_run.log` are the complete scan stdout.
`CHECK_OUTPUT.txt` summarizes the sector-averaged values and QC. The Slater
determinant basis reconstruction independently reproduces representative
ratios to less than `3e-14`. A direct periodic spin-space construction gives
exactly matching `H0` and `B` matrices and identical checked spectra at
`lambda=0.3,1` for `L=13,N=5,m=1`. Full outputs are in
`independent_qc_output.txt` and `spin_qc_output.txt`.

## Novelty and limits

The accepted #8723 result establishes free-point AGP growth and first-order
slope degeneracies but does not compute a finite-coupling ratio curve. The
primary literature comparison and exact section/equation/figure locators are
in [`novelty.md`](novelty.md). The result is restricted to `Delta=0`, small
finite rings, and fixed `N=5`; it is not a midpoint scaling result.

The accompanying [Paper Preview](paper_preview.pdf) has its source at
[`paper_preview.tex`](paper_preview.tex). The plain-text work log is
[`log.md`](log.md). No source PDFs or third-party code are included.
