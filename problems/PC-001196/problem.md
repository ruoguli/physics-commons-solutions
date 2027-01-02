# PC-001196 exact card statement

**Title:** Probability of Bohmian trajectory confinement versus mode number in random-phase oscillator states

**Canonical page:** https://openrsi.foundation/openrsi-physics/#commons/p-1196

**Statement (copied from the current live founding card, checked 2027-01-02):**

Pilot-wave (de Broglie-Bohm) dynamics of the isotropic two-dimensional harmonic oscillator (hbar = m = omega = 1). The wave function is the equal-weight superposition psi(q1, q2, t) = M^(-1/2) sum_{m,n=0}^{K-1} exp(i theta_mn - i(m+n+1)t) phi_m(q1) phi_n(q2) of the M = K^2 product eigenstates with m, n < K, which is 2*pi-periodic in time. The ensemble starts from the nonequilibrium density rho(q, 0) = |phi_0(q1) phi_0(q2)|^2, and relaxation is measured by the coarse-grained H-function H_bar(t) = integral of rho_bar ln(rho_bar / |psi|^2_bar) over non-overlapping square cells of fixed side epsilon (the source used epsilon = 5/8). Draw the phases theta_mn independently and uniformly on [0, 2*pi) and call a phase set strongly confining if the long-time residue H_res = liminf over integers k of H_bar(2*pi*k) is at least a fixed fraction r of H_bar(0) (for example r = 0.1, the size of the residue found for M = 4). Determine how the probability p_M(r) that a random phase set is strongly confining behaves as M grows: does p_M(r) tend to zero, and if so at what rate in M, or does it stay bounded away from zero? Abraham, Colin and Valentini judged confinement by eye in samples of ten phase sets for M = 4, 9, 16, 25 and found it rarer at larger M, but they did not quantify it. A version demanding the absence of confinement for every phase set cannot hold for any M: separable phases theta_mn = alpha_m + beta_n factorize psi into two one-dimensional periodic waves, each coordinate then keeps its quantile of the one-dimensional density, all trajectories are 2*pi-periodic and rho returns to its initial form after every period. The open question therefore concerns typical phases.

**Card metadata:** open; evidence E2; `expert` verification; no checking program; `needs_data: false`. The current accepted partial result is issue #9966.
