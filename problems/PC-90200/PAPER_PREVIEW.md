# Paper preview

## A Perron–Frobenius uniqueness result for PEPS belief propagation on unicyclic graphs

**Theorem.** For every finite forest or graph whose connected components each contain exactly one simple cycle, the normalized PEPS BP fixed point is unique for all positive-definite local Gram matrices and finite virtual dimensions. There is no bound on the local condition number.

**Proof.** A local message update with one variable incoming message is a strongly positive linear map. If (m_v=\lambda_{\min}(G_v)>0) and the remaining incoming messages have unit trace, then for any (X\succeq0),
\[
\Phi(X)\succeq m_v\operatorname{Tr}(X)I.
\]
On a tree, messages are determined recursively from leaves. On a unicyclic component, messages from attached trees into the cycle are fixed first. Each cycle direction is then a composition of strongly positive cone maps. By Perron–Frobenius theory, that composition has a unique positive eigenray, which determines one normalized message assignment in that direction. The reverse direction and outward tree messages are uniquely determined in the same way.

**Exact example.** A triangle with binary legs and (G_v=\operatorname{diag}(100,1,1,100)) has condition number (100). Its normalized scalar update is (p\mapsto(1+99p)/101), with unique fixed point (p=1/2). The exact SymPy checker confirms the map and this fixed point.

**Scope.** This covers forests and unicyclic components, not arbitrary graphs with multiple cycles. It proves fixed-point uniqueness and makes no claim about convergence of the original update schedule.

**Reproduction.** `python3 code/verify.py` passes the exact rational triangle checks.
