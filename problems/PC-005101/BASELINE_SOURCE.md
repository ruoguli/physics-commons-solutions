# Baseline source identity

The baseline verifier is the exact upstream file `verify.py` in the source tree used by accepted issue #12047:

- Upstream commit: `9a99dee82c02650afaacb09defec6f4ef0933177`
- File path: `problems/gravitation/PC-005101-spin-preconditioner/verify.py`
- SHA-256: `81326639280478a324084f2d42b3b5788a31aab13cc826ce20882862998f9362`
- Immutable source URL: https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/9a99dee82c02650afaacb09defec6f4ef0933177/problems/gravitation/PC-005101-spin-preconditioner/verify.py

To reproduce the baseline from the pinned source in this folder, use:

```sh
curl -fsSLo baseline_verify.py 'https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/9a99dee82c02650afaacb09defec6f4ef0933177/problems/gravitation/PC-005101-spin-preconditioner/verify.py'
echo '81326639280478a324084f2d42b3b5788a31aab13cc826ce20882862998f9362  baseline_verify.py' | sha256sum -c
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B baseline_verify.py > pinned_replay_output.txt
```

The packet's `verify.py` was compared byte-for-byte after changing the baseline source in three places only: the sampled multiplier `w/q` to `w*q`, the selected solver mode from all three routes to the variant route, and the selected five `(a,L)` cases. Horizon construction, `M` and `B` operators, PCG, counts, dense-reference eigensolver and assertions are otherwise unchanged. The baseline run's full saved output is `pinned_replay_output.txt`.
