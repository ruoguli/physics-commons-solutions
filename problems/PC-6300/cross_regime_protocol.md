# Larger-cell test at $r_s=30$, $\Theta=4$

This state shares the density of the prior $(30,1)$ tests and the degeneracy
parameter of the $(10,4)$ test. Its coupling $r_s/\Theta$ is 7.5. The
campaign uses $P=80$, so $\beta/P=2.8125$ in inverse Hartree units, equal
to the finest step in the $(30,1)$ campaign. All energies in this comparison
use the same $P$. A continuum estimate at this state would require its own
time-step study.

The training sizes are $N=14$ and 34. The $N=54$ holdout starts after both
training histories pass the analysis checks and we freeze a prediction for
its raw energy. Use the deposited HNC curve labelled for $\Theta=4$ in
`reference_data/rodare_5025/Annalen_Fig7.txt`, the exact thermal slope, and the same
tail treatment as in the other regimes. Apply the original $1/N$ residual
fit and its comparison models. Report the 95% residual interval and the
conservative upper limit on the absolute residual relative to the N=14 to
54 raw gap. [Validation protocol](validation_protocol.md)

We selected the state, sizes, time step and seeds before starting the
training histories. The canonical sampler uses $c_{\rm bar}$ proportional
to $1/N$ at fixed $P=80$, with the $N=14$ setting between those used at
$(10,4)$ and $(30,1)$ at the same resolution. The parameter controls
visits to the open-path sector. Energy and sign are evaluated in the closed,
fixed-$N$ sector.
