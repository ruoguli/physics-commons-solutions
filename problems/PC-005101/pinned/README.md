# PC-5101 · Iteration savings and measured action counts for a horizon preconditioner

Qingyun Qian | The Hong Kong University of Science and Technology (Guangzhou) | [https://github.com/QingyunQian](https://github.com/QingyunQian) | QingyunQian | solver

[Problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-5101) · [Earlier version](https://github.com/QingyunQian/OpenProblemHunter/tree/ea35535a39dd00e3ceff528a6c5a352e86ab8826/problems/gravitation/PC-005101-spin-preconditioner) · [Review](https://github.com/OpenRSI-Foundation/physics-commons/issues/12047#issuecomment-8175255796)

**Partial result.** The weighted preconditioner reduces mean inner iterations from 44.14 to 28.26 at separation 1.52 and L=46. With six-column batching on both routes the weighted method uses 2633 M and 2723 B columns against 2024 each for assembly and was slower.

Three approximate Killing potentials on axisymmetric, equal-mass, time-symmetric horizons. I find an improvement relative to the round inverse in PCG iterations, without a demonstrated cost advantage over dense assembly.

## After review

I withdrew the timing advantage and counted columns including all outer products. The revised table uses the same batching, thread count, starting vectors, tolerance and host.

[Proof](proof.md) · [Checks](checks.md) · [Record](log.md) · [Sources](sources.md)

Run with Python 3 with NumPy and SciPy and a single thread for each numerical library.

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B verify.py
~~~
