# Does thermal spin stiffness fix how much direction information two ordered 3D XY blocks share?

### Field

Statistical mechanics — continuous symmetry breaking, lattice magnets and classical information

### Statement

Settle the low-temperature three-dimensional XY case of Xun, Masaoka, Cao and Watanabe's stiffness conjecture [1, (94)–(96), Supplemental Material §VIII]. Use the ordinary cosine interaction, with no restriction on vortices. We specify the selected states and the two observations as follows.

On the cubic lattice write $S_x=(\cos\theta_x,\sin\theta_x)$. On periodic cubes take the density relative to product Haar measure proportional to
$$
 \exp\left(\beta\sum_{\langle x,y\rangle}S_x\cdot S_y+h\sum_x S_x^{(1)}\right),
$$
counting each nearest-neighbor bond once. The coupling is one and $\beta=1/T$. At fixed $h>0$ take an infinite-volume weak limit point; then take a weak limit point $\mu$ as $h\downarrow0$ through differentiability points of the infinite-volume pressure in the field [2, §1.2]. Here pressure means log partition function per site in the thermodynamic limit.

For integer $R\ge2$, draw two independent configurations on $B_R=[-R,R]^3\cap\mathbb Z^3$ from the marginal of $\mu$. Rotate both by the same independent uniform angle. Each observer sees just one rotated block and reports one of at most $R$ labels, using any measurable rule, possibly randomized with independent private randomness. Let $M_R(\beta,\mu)$ be the supremum of the mutual information between reports, in nats. This defines the shared-direction experiment directly: it is the separated-block law of the uniform phase mixture when the selected state clusters. No rate of decorrelation with distance is part of the problem.

Independently define $Z_L(\vartheta)$ at zero field on $\{0,\ldots,L\}\times(\mathbb Z/L\mathbb Z)^2$, $L\ge3$, with the same interaction, pinning all spins on the two end faces to angles $0$ and $\vartheta$, respectively. Integrate all other spins. Use the dimensionless stiffness
$$
 \rho_L(\beta)=\frac1L\left.\frac{d^2}{d\vartheta^2}[-\log Z_L(\vartheta)]\right|_{\vartheta=0},
 \qquad
 \kappa=\inf_{\varphi}\int_{\mathbb R^3}|\nabla\varphi|^2\,dx ,
$$
where $\varphi$ ranges over real smooth compactly supported functions equal to one near $[-1,1]^3$.

**Prove or disprove** that for every sufficiently large fixed $\beta$ and every such $\mu$,
$$
 \lim_{L\to\infty}\rho_L(\beta)
 =
 \limsup_{R\to\infty}\frac{e}{\pi\kappa R}\exp(2M_R(\beta,\mu)).
$$
Here $e$ is Euler's number. The assertion includes existence of the left limit. This makes explicit a stiffness-limit hypothesis in [1]; the right side uses its upper-limit convention, with output exponent one. The sizes have independent limits.

### Best known result

Xun et al. [1, November 2026] obtain the information constant in the ideal Bose gas and vortex-free Villain models. Their Supplemental Material §VIII gives sufficient conditions involving both measurement and preparation, and states that the microscopic comparisons for the unconstrained XY model remain open. Giuliani and Ott [2, published 2025] give an infrared bound and low-temperature expansions of spin observables, which by themselves do not identify this information constant. We found no resolution as of 17 December 2026 UTC.

Our attached partial results for review bound the liminf and limsup of the right-hand sequence between $\beta m^2$ and a number strictly below $\beta c$, where $m=\mathbb E_\mu S_0^{(1)}$ and $c=\mathbb E_\mu(S_0\cdot S_{(1,0,0)})$. Here $\beta>2G(0)$ and $G(0)<0.281$ is the origin value of the Green function of the unnormalized negative lattice Laplacian. Thus $\beta m^2\ge\beta-2G(0)$ by [2]. We use a capacity-weighted direction estimate, a Fisher-information upper bound and a correction for unobserved bond currents. These prove the leading $\frac12\log R$ term, but leave a gap at fixed temperature.

### Why it matters

A slow twist measures the energetic cost of changing the order direction. The conjecture says that the same response controls the precision with which arbitrary local observations can recover a shared direction. Such information constants can obstruct reversible conversion by local channels under the hypotheses of [1].

### How an answer can be checked

A proof must control the optimized information, including nonlinear readers, and the twist derivative in the stated order of limits. The attached notes give one sufficient route. A disproof must show failure at arbitrarily large inverse temperatures, e.g. a proved mismatch for some admissible states along such a sequence or nonconvergence of the pinned response there. Simulations or the leading logarithm alone cannot decide the constant. The example checker certifies a finite information gap between two temperatures, not the limiting identity; the analysis requires proof review.

### Sources

1. G. Xun, R. Masaoka, W. Cao and H. Watanabe, [Local-channel inequivalence within analytic symmetry-broken phases](https://arxiv.org/pdf/2611.26139v1), §§II.C, III, IV and Supplemental Material §§III.A and VIII, November 2026.
2. A. Giuliani and S. Ott, [Low temperature asymptotic expansion for classical O(N) vector models](https://doi.org/10.2140/pmp.2025.6.439), 2025; [preprint](https://arxiv.org/pdf/2302.07299v1), §§1.1–1.2, Proposition 1.2 and Appendix A.
3. T. A. Courtade, [Links between the Logarithmic Sobolev Inequality and the convolution inequalities for Entropy and Fisher Information](https://arxiv.org/pdf/1608.05431v1), 2016, (1)–(3), (11), for the Euclidean Stam inequality.
