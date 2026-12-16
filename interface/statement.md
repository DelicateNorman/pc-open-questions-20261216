# Does the capacity of entanglement grow at least as fast as entropy across a conformal interface?

### Field

Quantum field theory — conformal interfaces, entanglement spectra and modular Hamiltonians

### Statement

Prove or disprove the conjecture of Kusuki, Suzuyama and Tang [1, Eq. (4)]. Join two unitary $1+1$ dimensional conformal field theories (possibly different) by a conformal interface at $x=0$. Use the interface ground state on $[-L,L]$ with fixed conformal outer boundary conditions, and take $A$ to be the right half. The bipartition has one cut, at the interface. Keep the theories, interface and boundary conditions fixed in taking the scaling limit.

Let $\rho_A$ be the normalized reduced state with a local ultraviolet cutoff $\epsilon$. On its support put $K_A=-\log\rho_A$, using **natural** logarithms. Define the entropy and capacity of entanglement by

$$
S_A=\operatorname{Tr}(\rho_A K_A),\qquad
C_A=\operatorname{Tr}(\rho_A K_A^2)-S_A^2.
$$

Consider interfaces for which the universal leading coefficients exist, with $\ell=\log(L/\epsilon)$:

$$
S_A=\frac{c_{\rm eff}}{6}\ell+o(\ell),\qquad
C_A=\frac{c_{\rm cap}}{6}\ell+o(\ell).
$$

**Does every such unitary conformal interface satisfy $c_{\rm cap}\ge c_{\rm eff}$?** The target concerns the coefficients, not the finite terms at a particular regulator.

Equivalently, write $F(n)=\log\operatorname{Tr}\rho_A^n$ at fixed cutoff and $S_n=F(n)/(1-n)$ with the continuous value at 1. The question is whether

$$
\lim_{\ell\to\infty}\frac{1}{\ell}
\left.\frac{d}{dn}\frac{S_n}{1+1/n}\right|_{n=1}
=\frac{c_{\rm eff}-c_{\rm cap}}{24}\le0 .
$$

The derivative is taken before the scaling limit. Ordinary monotonicity of $S_n$ alone only gives $C_A\ge0$.

### Best known result

Kusuki, Suzuyama and Tang [1, October 2026] prove the bound for free boson and fermion interfaces with linear scattering, at leading order in a defect perturbation and in specific classical brane models. They also give partially transmitting examples with equality. Basu and Jejjala [2, November 2026] establish it at classical order for a reflection-symmetric class of holographic scalar walls. Gramaglia et al. [3] bound the energy transmission coefficient by $c_{\rm eff}$ and list the capacity comparison as a separate direction. We found no general proof or counterexample as of 16 December 2026.

Our notes give a sufficient condition on independent-mode spectra and a conditional two-sided comparison for asymmetric response equations motivated by [2]. The latter assumes explicit source, axis and endpoint conditions; it does not establish them for arbitrary interfaces.

### Why it matters

Entropy measures the mean modular energy. A lower bound on its variance at fixed leading entropy would constrain the entanglement spectrum and the finite-copy cost of converting entanglement into or from Bell pairs [1, Eqs. (1)–(4)]. General density matrices do not obey such a bound: a flat nonzero spectrum has zero capacity.

### How an answer can be checked

A proof must use hypotheses valid for general unitary conformal interfaces. Justify any replica continuation and any exchange of derivatives with a large-system limit. A counterexample should specify the two theories and interface, establish unitarity and conformal invariance, and give a strict reversed inequality for the leading coefficients, with control of subleading terms. A finite chain fit or an arbitrary list of Schmidt weights is insufficient. The programs check benchmark spectra and a reduced response calculation; the general CFT step needs expert review.

### Sources

1. Y. Kusuki, K. Suzuyama and Y. Tang, [Entanglement Requires Fluctuations at Conformal Interfaces](https://arxiv.org/pdf/2610.02309v1), 1 October 2026, Eqs. (3)–(6), (17), Discussion and Supplement §§S1–S2.
2. P. Basu and V. Jejjala, [Bounds on entanglement fluctuations at holographic interfaces](https://arxiv.org/pdf/2611.29699v1), 22 November 2026, Eqs. (3)–(5), Outlook and Supplement §§S1–S5, S9.
3. E. Gramaglia, A. Karch, H. Ooguri and M. Wang, [Entanglement Across A Conformal Interface Is Bounded Below By Energy Transmission](https://arxiv.org/pdf/2611.39186v1), 29 November 2026, abstract and discussion of Ref. [31].
