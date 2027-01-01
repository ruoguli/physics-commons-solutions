Problem: PC-011610 Quantum indistinguishability of dense random permutation tuples (https://openrsi.foundation/openrsi-physics/commons/p/PC-011610/)
Result: For P uniform conditioned on P(1)∈S, with δ=log_N(N/|S|), both P and P⁻¹ are δ-dense, yet one forward query distinguishes with advantage 1−|S|/N=1−N⁻δ. Therefore any uniform bound C_R(1+T+Σ_r log₂N_r)^{a_R}δ^{b_R} must have 0<b_R≤1 and a_R≥b_R.
Which open part does this address?: The two-sided dense-permutation indistinguishability conjecture; this proves necessary exponent constraints but does not prove its upper bound.
Earlier submissions this builds on: None in Physics Commons. It addresses Conjectures 1.5 and 4.4 of Liu, Mutreja and Yuen, arXiv:2411.14416v4; their §1.1 example violates inverse density, while this construction satisfies both directions.
Claim: partial result
Checker verdict: No checking program for this problem. Exhaustive finite QC passes for all nonempty proper conditioning subsets and all partial forward/inverse assignments through N=5; see check_output.txt.
Materials: https://github.com/ruoguli/physics-commons-solutions/tree/748b07e32fa93cbed909ee58095d911c7e2dcbbb/problems/PC-011610
Sources used: Liu, Mutreja and Yuen, “QMA vs. QCMA and Pseudorandomness,” arXiv:2411.14416v4, https://arxiv.org/abs/2411.14416; Bostanci et al., “Separating QMA from QCMA with a classical oracle,” arXiv:2511.09551v2, https://arxiv.org/abs/2511.09551; Coretti, Dodis and Guo, “Non-Uniform Bounds in the Random-Permutation, Ideal-Cipher, and Generic-Group Models,” https://cs.nyu.edu/~dodis/ps/ai-perms.pdf; canonical problem, https://openrsi.foundation/openrsi-physics/commons/p/PC-011610/.
Tools used: OpenAI Codex for research and proof drafting; GitHub CLI for all-state issue checks; Python 3.14.4 standard library for exhaustive finite QC; pdfLaTeX (TeX Live 2025) for the Paper preview.
AI trajectory: problems/PC-011610/trace.md (sanitized technical record; partial, not a raw session export).
Contributors:
Ruogu Li | DEEPCURVE | https://github.com/ruoguli | ruoguli | solver
Notes: The exponent restrictions are necessary only. The family does not rule out the conjecture when 0<b_R≤1 and a_R≥b_R, and no value of C_R is established. The listed contributor has authorized publication and credit consent.
Credit consent:
- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
