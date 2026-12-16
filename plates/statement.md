# Do uniformly random full packings of square plates on the cubic lattice have simultaneous sublattice order?

### Field

Statistical mechanics — hard particles, random tilings and spontaneous symmetry breaking

### Statement

For even $L\ge4$ take the discrete torus $(\mathbb Z/L\mathbb Z)^3$. A plate with head $x$ covers the four sites $x,x+e_i,x+e_j,x+e_i+e_j$ for $1\le i<j\le3$, with $e_i$ the coordinate unit vectors. Use the uniform distribution on **all** tilings by these plates. Each site is covered exactly once. There is no attraction, orientation bias, boundary pinning or restriction to a particular sector of local moves.

Let $H(x)$ be the indicator that $x$ is a head. With $V=L^3$ set

$$
\ell_i=V^{-1}\sum_x(-1)^{x_i}H(x),\qquad M_L=(\ell_1\ell_2\ell_3)^2.
$$

Prove or disprove the prediction of sublattice order at the isotropic fully packed point, in the following precise sense:

$$
\liminf_{\substack{L\to\infty\\L\ {\rm even}}}\mathbb E M_L>0.
$$

This is the square of the order parameter in [1, Eq. (5)] divided by $729$. It asks for simultaneous order in a sample. Positivity of the three separate second moments could also occur in a symmetric mixture of states each ordered in only one or two directions.

### Best known result

Rakala et al. [1] report numerical evidence for this phase at and near equal fugacities. The different local observable in [1, Eq. (12) and Fig. 16] is not the target. Mandal et al. [2] simulate a related ensemble allowing vacancies. He [3, Theorem 1.1] proves columnar order at low temperature for a model with a strictly positive lateral attraction. The ordered phases there break translation symmetry in two directions; the theorem does not apply at zero attraction. We found no proof or refutation of the stated inequality as of 16 December 2026.

Our accompanying note proves an upper bound $\limsup\mathbb E M_L\le(25/186)^6$ using local resampling, and two exact enumerations agree at $L=4$. Neither proves positivity in the limit.

### Why it matters

There is no energy preference between fully packed configurations. A positive answer would show that exclusion and the number of ways to tile are enough to sustain a period-two signal in all three directions together. At issue is whether the signal seen in simulations survives unrestricted sampling and the thermodynamic limit.

### How an answer can be checked

A proof should give a strictly positive lower bound uniform over all sufficiently large even sizes. A disproof can give an unbounded even subsequence on which the expectation tends to zero. Account for all periodic tilings with the correct weights; a special family of tilings, a different boundary condition, a fit to finitely many sizes or the existence of a symmetry-broken Gibbs state by itself is insufficient. The programs check finite counts, conventions and ingredients of the upper bound. The infinite-size argument requires review.

### Sources

1. G. Rakala et al., [Spontaneous layering and power-law order in the three-dimensional fully-packed hard-plate lattice gas](https://arxiv.org/pdf/2109.02619v2), Eqs. (2)–(5), Table I, Figs. 2–3 and Sec. VI; [Phys. Rev. E 107, 064137 (2023)](https://doi.org/10.1103/PhysRevE.107.064137).
2. D. Mandal et al., [Phases of the hard-plate lattice gas on a three-dimensional cubic lattice](https://arxiv.org/pdf/2109.02611v2), Eqs. (13) and (17), Sec. III; [Phys. Rev. E 107, 064136 (2023)](https://doi.org/10.1103/PhysRevE.107.064136).
3. Q. He, [Discotic columnar phase in a three-dimensional monomer-tetramer model of Heilmann and Lieb with side-to-side attraction](https://arxiv.org/pdf/2611.34796v2), Theorem 1.1 and the subsequent comparison to zero attraction, November 2026.
