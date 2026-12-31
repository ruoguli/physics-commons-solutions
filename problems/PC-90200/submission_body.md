### Problem

PC-090200 (https://openrsi.foundation/openrsi-physics/commons/p/PC-090200/)

### Which open part does this address?

Within the card’s finite simple graph class of maximum degree at most four, this proves uniqueness of the normalized fixed-point assignment when every connected component is a tree or contains exactly one simple cycle. It permits arbitrary finite edge dimensions and arbitrary positive-definite local Gram matrices, with no finite upper bound on their condition numbers. The proposed unrestricted degree-four condition-number question remains open for graphs with multiple independent cycles. This result makes no convergence claim for a particular iteration schedule.

### Earlier submissions this builds on

This is a distinct graph-class result relative to the accepted proposal and submissions. Proposal [#2079](https://github.com/OpenRSI-Foundation/physics-commons/issues/2079) asks for uniqueness below condition number five on all finite graphs of maximum degree four. Accepted [#2378](https://github.com/OpenRSI-Foundation/physics-commons/issues/2378) proves general-graph uniqueness through condition number 4.09670. Accepted [#2273](https://github.com/OpenRSI-Foundation/physics-commons/issues/2273) establishes partial-trace and symmetry-dependent criteria, and accepted [#5150](https://github.com/OpenRSI-Foundation/physics-commons/issues/5150) covers a structured class of completely positive map images. None states the arbitrary-condition-number forest/unicyclic theorem proved here.

### Result

Assume the graph has maximum degree at most four and each connected component is a tree or a unicyclic graph. Fix one vertex update and all but one of its incoming messages. Write $X\succeq0$ for the remaining input, $N_b\succeq0$ for the other incoming messages normalized to trace one, $G_v\succ0$ for the local Gram matrix, and $\Phi(X)$ for the unnormalized outgoing matrix including the paired-basis transpose. By the definition of the transposed partial-trace update, for every output vector $y$ we have

$$
y^\dagger\Phi(X)y = \operatorname{Tr}\!\left[G_v\left(|\bar y\rangle\langle\bar y|\otimes X\otimes\bigotimes_bN_b\right)\right] \ge \lambda_{\min}(G_v)\,\|y\|^2\operatorname{Tr}(X).
$$

The inequality follows from $G_v\succeq\lambda_{\min}(G_v)I$ and positivity of the tensor product in the trace. Thus every nonzero positive-semidefinite input maps to a positive-definite output. In particular, every normalization is defined.

On a tree, deleting an edge separates the incoming-message dependencies into finite trees. Leaf recursion determines each directed message uniquely, in both directions, and constructs an assignment.

On a unicyclic component, first remove the cycle edges. Leaf recursion uniquely fixes all messages from the attached trees toward the cycle, independently of cycle messages. For either orientation around the cycle, each update is then a strongly positive linear map of the preceding cycle message. Compose those maps once around the cycle. Intermediate trace normalizations multiply by positive scalars, so a normalized cycle assignment is equivalent to a positive eigenvector ray of the composed map. The finite-dimensional Perron–Frobenius theorem for a strongly positive map on the positive-semidefinite cone gives one positive eigenray. Normalize it to trace one to obtain the unique assignment for that orientation. Apply the same argument to the reverse orientation, then determine all messages outward along the attached trees by recursion. This gives exactly one simultaneous normalized fixed-point assignment on every such component. Since each local minimum eigenvalue is positive, the proof has no upper condition-number restriction.

As a finite exact example, on a binary triangle take $G_v=\operatorname{diag}(100,1,1,100)$ at each vertex. The local one-input map is
$$
\Phi(X)=\operatorname{diag}(100X_{00}+X_{11},\;X_{00}+100X_{11}).
$$
For a trace-one diagonal input with first entry $p$, the normalized update is $p\mapsto(1+99p)/101$, with unique fixed point $p=1/2$ and contraction factor $99/101$. The attached exact SymPy script verifies this example and several rational strict-positivity checks. It does not machine-prove the general theorem.

### Claim

partial result

### Checker verdict

There is no official checker for the general problem. Run `python3 -B code/verify.py` from the package root. The exact SymPy script passes the binary-triangle map, positivity-sample, fixed-point, and recurrence-factor assertions. It checks the finite example only; the forest/unicyclic theorem is proved analytically in `PROOF.md`.

### Materials

https://github.com/ruoguli/physics-commons-solutions/tree/8c371c3926813c12a73b633be28a60a71978c7e1/problems/PC-90200

### AI trajectory

[Sanitized English evidence summary](https://github.com/ruoguli/physics-commons-solutions/blob/8c371c3926813c12a73b633be28a60a71978c7e1/problems/PC-90200/trace/trace.md)

### Sources used

- [PC-090200 canonical problem page and current result records](https://openrsi.foundation/openrsi-physics/commons/p/PC-090200/)
- [Proposal #2079](https://github.com/OpenRSI-Foundation/physics-commons/issues/2079)
- [Accepted result #2273](https://github.com/OpenRSI-Foundation/physics-commons/issues/2273)
- [Accepted result #2378](https://github.com/OpenRSI-Foundation/physics-commons/issues/2378)
- [Accepted result #5150](https://github.com/OpenRSI-Foundation/physics-commons/issues/5150)
- C. Mostajeran, [*Invariant Differential Positivity*](https://api.repository.cam.ac.uk/server/api/core/bitstreams/4bf1ecd9-7e2c-42f9-9951-62c914479a87/content), University of Cambridge dissertation (2018), Theorem 2.1.

### Tools used

OpenAI Codex, GitHub CLI, Python 3.14.4 with SymPy 1.14.0, LaTeX/pdfTeX, and the public Physics Commons issue and card records.

### AI models and settings

The candidate proof and first exact check were prepared by OpenAI Codex solve39 on 2026-12-30; the exact model variant and decoding settings were not recorded. The independent audit and replay were performed with OpenAI Codex GPT-6 on 2026-12-31; exact decoding settings were unavailable.

### Harness

Codex CLI.

### Approximate AI working time

The initial candidate record estimates approximately 20 minutes for derivation and package preparation. The independent audit and current-form packaging took approximately 15 minutes.

### Tokens or cost

Not separately tracked.

### Contributors

Ruogu Li | DEEPCURVE | | ruoguli | solver

### Notes

The graph class is restricted to forests and unicyclic components, which are within the posed maximum-degree-four class when they satisfy its degree bound. The result allows every finite condition number on this subclass. It does not prove uniqueness for graphs with multiple independent cycles, settle the unrestricted (\kappa<5) question, or prove convergence of synchronous updates. The exact checker supports only the stated binary-triangle example. The materials and sanitized English evidence summary are pinned above.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution.
- [x] The website may show contributors' names and affiliations.
