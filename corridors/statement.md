# Can Ising dynamics alternate between both phases from an initial field with inverse-radius prediction error?

### Origin

Newly posed from my own research

### Field

Statistical mechanics — phase ordering, stochastic spin dynamics and spatial correlations

### Statement

On $\mathbb Z^2$ take the nearest-neighbor ferromagnetic Ising model with coupling one, zero field and finite inverse temperature $\beta$. Give each site an independent rate-one Poisson clock. At a ring replace that spin by plus with probability
$$
 \frac{e^{\beta h}}{e^{\beta h}+e^{-\beta h}},
 \qquad h=\text{sum of the four neighboring spins},
$$
and by minus otherwise. Use independent update uniforms. Denote by $\mu_\beta^\pm$ the infinite-volume Gibbs phases obtained from square boxes with all-plus or all-minus boundary.

Let $U=(U_x)$ be independent uniform labels on $[0,1]$, independent of the dynamics. A measurable rule $f$ on label configurations generates initial spins by
$$
 \sigma_x(0)=f((U_{x+y})_{y\in\mathbb Z^2})\in\{-1,1\}.
$$
Require a finite constant $C$ and measurable spin-valued rules $f_R$ such that, for **every** integer $R\ge1$,
$$
 \Pr\{ f(U)\ne f_R((U_y)_{y\in[-R,R]^2\cap\mathbb Z^2})\}\le C/R.
$$
Use the same labels at all radii. Prediction need not certify the spin exactly from any finite window.

**Prove or disprove** the following assertion. There exists a finite $\beta_0$ such that for every finite $\beta>\beta_0$ and every $0<\varepsilon<1/2$, one can choose such rules with
$$
 \Pr\{\sigma_0(0)=+1\}>1-\varepsilon
$$
and two deterministic sequences of times going to infinity along which the law of the evolving field tends respectively to $\mu_\beta^+$ and $\mu_\beta^-$. Convergence means convergence on every fixed finite set, averaging over both the initial field and the dynamics. The initial law is fixed throughout each experiment; the rules and $C$ can depend on $\beta,\varepsilon$.

### Best known result

Köppl and Steenbeck [1, November 2026, Theorem 2.1 and Corollary 2.3] obtain both phases as subsequential limits for generic translation-invariant laws, including spatially ergodic examples at arbitrarily high plus density. Their randomly shifted periodic corridors do not give the stated approximation bound. Gheissari and Sly [2, May 2026, Theorem 1] prove rapid plus ordering from sufficiently strongly biased **independent** spins. PC-2566 asks about weaker independent biases. Here independence is imposed on the underlying labels, not on the spins. We found no previous answer to the inverse-radius question as of 17 December 2026 UTC.

### What has been tried

Our attached partial result for review uses [1,2] and the polynomial mixing theorem of Ganguly and Gheissari [3, December 2026]. For each sufficiently large fixed $\beta$ it gives the two limits with prediction error $O(R^{-s})$ for any
$$
 1/2<s<1/2+1/(4K),
$$
where $K\ge4$ is any integer exceeding the plus-boundary mixing exponent of [3] by more than two.

We tile using local priority maxima, then prepare only the needed part of a large grid with a smaller independent grid. This improves on a single grid. But two separated row segments can still share a rare corridor. Their joint statistics force error at least $cR^{-s}$ along a subsequence even if one recodes the same law. This rules out that construction at exponent one; it is not a general impossibility result.

### Why it matters

With inverse-radius error the expected number of wrong predictions in an $R$ by $R$ box is at most proportional to its perimeter. Can order on such sparse sets still repeatedly reverse macroscopic phase selection? This would help distinguish the role of spatial organization from the initial magnetization in low-temperature relaxation [1,2].

### How an answer can be checked

An affirmative answer must verify the common-label prediction bound at every radius and the two subsequential limits for a single law at each specified temperature and bias. A disproof must rule out all eligible laws for some deficiency at arbitrarily large inverse temperatures. A sufficiently strong convergence or correlation obstruction with proof would qualify. The attached rational checker certifies a lower bound on prediction error in one finite-scale construction. The infinite-time assertion requires proof review; simulations and finite boxes alone do not decide it.

### Sources

1. J. Köppl and Y. Steenbeck, [Generic non-convergence of low-temperature Ising Glauber dynamics on the square lattice](https://arxiv.org/pdf/2611.34193v1), 25 November 2026, §§2–4, especially Proposition 3.3 and Lemma 4.1.
2. R. Gheissari and A. Sly, [Rapid phase ordering of Ising dynamics on the square lattice](https://arxiv.org/pdf/2605.08052v1), 8 May 2026, Theorem 1 and Lemmas 3.3 and 3.5.
3. S. Ganguly and R. Gheissari, [Polynomial mixing for 2D Ising with plus boundary conditions](https://arxiv.org/pdf/2611.31180v2), 15 December 2026 version, Theorem 1.1.
4. Physics Commons, [PC-2566: Rapid low-temperature planar Ising ordering from any strict initial majority](https://openrsi.foundation/openrsi-physics/#commons/p/PC-2566), related independent initial-state problem.
