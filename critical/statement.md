# Does the Neumann gap tend to 1/4 at the condensation threshold of microcanonical Brownian motion?

### Field

Statistical mechanics — equilibration, condensation and spectral gaps

### Statement

For each integer $N\ge 5$ consider

$$
 M_N=\{q\in[0,\infty)^N:\ \sum_i q_i=N,\ \sum_i q_i^2=2N\}.
$$

Use the metric induced by Euclidean distance in the **occupations** $q_i$ and normalized $(N-2)$-dimensional surface area $\mu_N$. Write $\nabla_M$ for the intrinsic gradient. Define the gap of the negative Neumann Laplacian by

$$
 \lambda_N=\inf_{f\in H^1(M_N),\ {\rm Var}_{\mu_N}(f)>0}
 \frac{\int |\nabla_M f|^2\,d\mu_N}{{\rm Var}_{\mu_N}(f)}.
$$

Use the full first Sobolev space on the open part of the constraint sphere where all $q_i>0$, with no imposed boundary values. This includes even $N$, when some faces meet nontransversally. For reflecting Brownian motion with generator $\Delta_M/2$ the relaxation time is $2/\lambda_N$.

Prove or disprove the critical prediction of Arezzo and Scardicchio [1, Concluding Summary, p. 37]:

$$
 \lim_{N\to\infty}\lambda_N=\frac14 .
$$

This concerns exactly the critical energy per site $2$, not an approach to it through other energies or the dynamics of complex amplitudes.

### Best known result

Arezzo et al. [2, §7] interpreted earlier simulations as suggesting a closing gap at criticality. The newer preprint [1, November 2026, Theorem V.1(ii)] proves $\lambda_N\ge c N^{-4}\exp(-16N^{1/3})$ for large $N$. Its concluding summary suggests equality in the asymptotic upper bound $1/4$. Fixed marginals converge to independent exponentials [3, Theorem 1.1]. We found no resolution as of 16 December 2026.

For review, our note proves that the infimum **restricted** to functions of any prescribed $d_N$ occupations tends to $1/4$ whenever $1\le d_N=o(\sqrt N)$. This includes trial functions varying with $N$ and gives the unrestricted limsup bound. It does not control arbitrary collective modes.

### Why it matters

The question distinguishes a finite limiting relaxation time of eight from slower collective relaxation at the condensation threshold. Observing a single correlation function need not detect the slowest mode [1, Eqs. (2)–(4)]. Fixed energies above the threshold already exhibit stretched-exponential relaxation [1].

### How an answer can be checked

A matching lower bound requires a Poincaré inequality with constant $4+o(1)$ for **all** functions in the stated form domain. A disproof could exhibit trial functions along infinitely many sizes with quotients at most $1/4-\delta$ for some fixed $\delta>0$. A computer-assisted argument would need certified bounds uniform over the claimed sizes, including control of boundary regions. Finite simulations and convergence of finitely many marginals do not settle this.

### Sources

1. C. Arezzo and A. Scardicchio, [An entropic barrier to equilibration in the discrete nonlinear Schrödinger equation: Rigorous bounds for the microcanonical Brownian motion](https://arxiv.org/pdf/2611.02025v1), §§III–V, Theorem V.1(ii), Proposition V.3 and Concluding Summary p. 37.
2. C. Arezzo, F. Balducci, R. Piergallini, A. Scardicchio and C. Vanoni, [Localization in the Discrete Non-linear Schrödinger Equation and Geometric Properties of the Microcanonical Surface](https://doi.org/10.1007/s10955-021-02870-7), J. Stat. Phys. 186, 24 (2022), [preprint §7](https://arxiv.org/pdf/2102.10298v3).
3. S. Chatterjee, [A note about the uniform distribution on the intersection of a simplex and a sphere](https://arxiv.org/pdf/1011.4043v3), Theorem 1.1.
