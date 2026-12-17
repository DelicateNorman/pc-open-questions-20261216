# How many quaternionic Kuramoto oscillators are needed for an attracting non-real locked state?

### Origin

Newly posed from my own research

### Field

Nonlinear dynamics and statistical physics — synchronization of coupled oscillators

### Statement

Consider the quaternionic Kuramoto flow [1, Eqs. (11)–(12)] with positive real coupling on the complete graph. Use time units in which the coefficient of the interaction sum is one. Work in the frame of the mean natural frequency. At $N\ge2$ sites write the phase as a real angle $w_i$ modulo $2\pi$ and an imaginary vector $v_i\in\mathbb R^3$. Put $d_{ij}=\|v_j-v_i\|$ and $h(d)=\sinh(d)/d$ with $h(0)=1$. The equations are
$$
 \dot w_i=\omega_i+\sum_{j\ne i}\sin(w_j-w_i)\cosh d_{ij},
 \qquad
 \dot v_i=\sum_{j\ne i}\cos(w_j-w_i) h(d_{ij})(v_j-v_i).
$$
We may choose any real frequencies $\omega_i$ with sum zero, including repeated values.

Call an equilibrium non-real if the $v_i$ are not all equal. For its real $4N$-dimensional Jacobian $J$, remove exactly the symmetry directions
$$
 \mathcal T=\{(\delta w_i,\delta v_i)_{i=1}^N:
 \delta w_i=\alpha,\ \delta v_i=b+\Omega v_i,\
 \alpha\in\mathbb R,\ b\in\mathbb R^3,\ \Omega\in\mathbb R^{3\times3},\ \Omega^\top=-\Omega\}.
$$
These are common translations and rotations, so $J\mathcal T=0$. Require every eigenvalue of the induced map on $\mathbb R^{4N}/\mathcal T$ to have strictly negative real part. In particular no further zero or purely imaginary modes are allowed.

**What is the smallest $N$ admitting such an equilibrium?** Prove existence at that size and impossibility at every smaller size, or prove nonexistence for all sizes. The test allows arbitrary three-dimensional imaginary configurations and unrestricted perturbations.

### Best known result

Hsiao, Lo and Wang [1] study bounded differences and synchronized solutions, including two oscillators and a planar reduction for three. Their proposed count for the reduced flow near Eq. (102) is a different question. Thümler et al. [2] give evidence of stable non-real locks in the complexified model. That model is an invariant plane here, with two additional transverse copies of a real weighted Laplacian needed for full stability. See also [3] for complex phase dynamics. We found no minimum-size theorem for this full test.

We submit for review $4\le N_{\min}\le7$. For seven sites our example has three states of multiplicities $1,1,5$. We obtain a sharp result under the restriction of at most three distinct states: seven is minimal even allowing arbitrary multiplicities and perturbations splitting each group. We also exclude noncollinear imaginary positions at four sites. It remains to decide whether four, five or six sites can work with at least four distinct states.

### What has been tried

Equal spacings are not generally preserved for $N\ge4$: take four sites with descending real phases in steps of $\pi/3$, zero imaginary parts and equally spaced descending frequencies. Direct substitution gives a difference of $\sqrt3/2$ between the first and second gap velocities. We therefore use the original flow. For three groups, force balance and the full linearization reduce attraction to strict polynomial inequalities in two variables. Two exact sign decompositions exclude smaller examples in this class. Numerical searches on a larger complex branch did not certify a smaller example. For more groups the transverse block can have higher rank, and conditions on the in-plane eigenvalues alone do not decide attraction.

### Why it matters

Stable complex locks can survive beyond the classical locking threshold [2]. Embedding a complex solution into a quaternionic oscillator adds directions in which it may be unstable. The minimum size would locate the first population for which attraction survives these extra perturbations.

### How an answer can be checked

For an upper witness give the frequencies, configuration and rigorous equilibrium and spectral certificates, including the exact dimension of the symmetry space. An interval existence proof must establish a true equilibrium, not just a small residual. Our checker tests rational parameters of three-group constructions by exact arithmetic. A lower bound must cover coincident states and all frequency choices, with expert review or a checkable exhaustive argument.

### Sources

1. T.-Y. Hsiao, Y.-F. Lo and W. Wang, [Synchronization in the quaternionic Kuramoto model](https://arxiv.org/pdf/2309.01893v3), 21 January 2024, §2, §4 and conclusion.
2. M. Thümler, S. G. M. Srinivas, M. Schröder and M. Timme, [Synchrony for weak coupling in the complexified Kuramoto model](https://arxiv.org/pdf/2404.19637v1), April 2024 preprint version, Eq. (2) and Figs. 1 and 4.
3. T.-Y. Hsiao, Y.-F. Lo and W. Wang, [Synchronization in the complexified Kuramoto model](https://arxiv.org/pdf/2502.20614v2), version of 18 October 2025, especially §5.
