# Forest and unicyclic components: uniqueness for all finite condition numbers

## Theorem

Consider the fixed-point equations in PC-90200. Suppose every connected component of the finite graph is either a tree or a unicyclic graph (a connected graph with exactly one simple cycle). For every finite choice of edge dimensions $D_e\ge2$ and positive-definite local Gram matrices $G_v$, there is exactly one normalized simultaneous fixed-point assignment. There is no upper bound on $\kappa=\max_v\lambda_{\max}(G_v)/\lambda_{\min}(G_v)$. 

The statement concerns fixed-point uniqueness only; it does not assert convergence of synchronous or asynchronous iteration.

## Local map is strongly positive

Fix a vertex $v$, an output edge $e\in\partial v$, and one input edge $f\in\partial v\setminus\{e\}$. First suppose the other incoming messages at $v$ are fixed trace-one positive matrices $N_b\succeq0$. Define the unnormalized map on the one remaining input $X\succeq0$ by

\[
 \Phi_{v;e,f}(X)=\left(\operatorname{Tr}_{\partial v\setminus\{e\}}
 \left[G_v\left(I_e\otimes X_f\otimes\bigotimes_bN_b\right)\right]\right)^{\mathsf T}.
\]

This map is linear on Hermitian matrices and preserves the positive-semidefinite cone. Let $m_v=\lambda_{\min}(G_v)>0$. For any output vector $y$, cyclicity of trace and the fact that $X_f$ and the $N_b$'s act on different tensor factors give

\[
 y^\dagger\Phi_{v;e,f}(X)y
 =\operatorname{Tr}\!\left[G_v\left(|\bar y\rangle\langle\bar y|_e\otimes X_f\otimes\bigotimes_bN_b\right)\right]
 \ge m_v\,\|y\|^2\operatorname{Tr}(X)\prod_b\operatorname{Tr}(N_b)
 =m_v\,\|y\|^2\operatorname{Tr}(X).
\]

Thus every nonzero $X\succeq0$ is mapped to a positive-definite matrix. The transpose does not affect this order bound. In particular, normalizing the output is always well-defined.

## Tree components

For a leaf $v$ with neighbor $w$, the message $v\to w$ has no incoming-message arguments. Its output is the normalized partial trace of $G_v$, hence is uniquely determined and positive definite. Removing leaves successively determines all messages directed toward any chosen root. Starting at the other leaves determines the reverse directions. Equivalently, each directed message in a finite tree can be evaluated recursively from the leaves on its side of the removed edge. No directed dependency cycle exists, so the simultaneous assignment is unique and exists.

## Unicyclic components

Remove the unique cycle edges. Each remaining component is a tree attached to one cycle vertex. Messages from these trees toward the cycle are fixed uniquely by the same leaf recursion, independently of messages on the cycle. Once cycle messages are known, all messages from the cycle outward are also determined by recursion.

At each cycle vertex, all non-cycle incoming messages are therefore fixed trace-one positive matrices. The outgoing message along one orientation of the cycle is a normalized strongly positive linear map of the incoming message from the preceding cycle edge. Let these maps, in cyclic order, be

\[
 \Phi_0:\mathcal H_{n-1}\to\mathcal H_0,\quad
 \Phi_1:\mathcal H_0\to\mathcal H_1,\quad\ldots,\quad
 \Phi_{n-1}:\mathcal H_{n-2}\to\mathcal H_{n-1}.
\]

Composing once around the cycle gives a strongly positive linear map

\[
 T=\Phi_0\circ\Phi_{n-1}\circ\cdots\circ\Phi_1
 :\operatorname{Herm}(\mathcal H_0)\to\operatorname{Herm}(\mathcal H_0).
\]

Intermediate message normalizations multiply by positive scalars only. Consequently, a normalized cycle fixed point is precisely a trace-one positive eigenvector of $T$. The finite-dimensional Perron–Frobenius theorem for a strongly positive map on the positive-semidefinite cone gives a positive eigenvector on a unique positive ray. Normalizing its trace gives exactly one cycle message. Applying the same argument to the reverse orientation gives exactly one message assignment in that direction. The tree branches then have their unique recursively determined messages.

The local positivity estimate applies at every finite κ, since each $G_v\succ0$ has $m_v>0$. Hence the conclusion has no condition-number ceiling.

## Exact high-condition-number example

On a triangle with binary virtual legs, set every local Gram matrix to

\[
 G=\operatorname{diag}(100,1,1,100),
\]

using the basis order $00,01,10,11$. Its condition number is $100$. The one-input message map is exactly

\[
 \Phi(X)=\operatorname{diag}(100X_{00}+X_{11},\;X_{00}+100X_{11}).
\]

For any trace-one positive input, its normalized output is diagonal. If the first diagonal entry is $p$, the update is

\[
 p\longmapsto\frac{1+99p}{101}.
\]

This affine map has the unique fixed point $p=1/2$ and contraction factor $99/101<1$. Thus this triangle has the unique fixed point $I/2$ on every directed edge, despite $\kappa=100>5$. The exact script in `code/verify.py` checks these identities and verifies strict positivity on sample rational inputs. The theorem above establishes uniqueness for arbitrary positive-definite local matrices on every unicyclic component.

## Scope

This result does not settle graphs with two or more independent cycles. The accepted #2378 result remains stronger for such general graphs in its condition-number range. Our result gives an unbounded-κ theorem on the stated graph subclass.

## Cone Perron--Frobenius reference

The only general theorem invoked is the finite-dimensional Perron theorem for a linear map (T) satisfying (T(K\\setminus\\{0\\})\\subset\\operatorname{int}K) on a proper cone: it has a unique positive eigenvector up to scale. A statement in this form appears as Theorem 2.1 of C. Mostajeran, *Invariant Differential Positivity*, PhD dissertation, University of Cambridge (2018), available at <https://api.repository.cam.ac.uk/server/api/core/bitstreams/4bf1ecd9-7e2c-42f9-9951-62c914479a87/content>.
