# Does the square-lattice Heilmann–Lieb model with lateral attraction stay nematic at high chemical potential?

### Field

Statistical mechanics — liquid crystals, interacting monomer–dimer models, symmetry breaking

### Statement

Resolve the two-dimensional high-density regime left open in [1, p. 3, just before (1.1)]. Use **Model II** of [2]. A configuration is a matching of nearest-neighbor bonds of $\mathbb Z^2$. Uncovered vertices are allowed. For the link count $L$, count a horizontal lattice bond if **both** its endpoints are covered by vertical dimers, and a vertical bond if both endpoints are covered by horizontal dimers. Count each qualifying bond once. The formal energy is
$$
 H=-\mu\,(\text{number of dimers})-b L .
$$
In particular the two parallel dimers need not be opposite edges of one plaquette. A Gibbs law at inverse temperature $\beta$ has the usual DLR condition: given the exterior of any finite edge set, sample compatible assignments inside with relative weights $\exp(-\beta\Delta H)$, counting all changed terms including those across the boundary.

For every fixed $b>0$ and finite $\mu\ge2b$, is there $\beta_0<\infty$ such that at every finite $\beta\ge\beta_0$ the following holds?

* There are two fully translation-invariant Gibbs laws $P_H,P_V$, exchanged by swapping axes, each extreme among **all** Gibbs laws. In $P_H$ the probability that the origin is covered horizontally exceeds the probability of vertical coverage.
* Every Gibbs law invariant under translations by **some full-rank sublattice** is a convex combination of $P_H,P_V$.

This asks for the phase classification in [1, Proposition 5.1] beyond its scale-separation assumption. Include $\mu=2b$. No particular correlation length or rate of decay is required.

### Best known result

Heilmann and Lieb [2, 1979] established orientational ordering at low temperature. He [1, October 2026, Theorem 1.1 and Proposition 5.1] proves the two-phase classification and anisotropic exponential decay for $-2b<\mu<2b$ in dimension two. His proof uses a separation of defect scales that is lost at the upper endpoint. The earlier result [3] uses collinear attraction (Model I); the later paper [4] resolves a three-dimensional tetramer question (Model III). We found no resolution of the above Model II regime as of 17 December 2026 UTC.

Partial results in the attached proofs, submitted for review: put $v=e^{-3\beta b}$. For the thermodynamic log partition function per vertex **after adding** $(\mu+2b)/2$ per vertex to the energy, the leading term at fixed $\mu>2b$ is $v/\pi$. At equality it is $Fv$ with $0.769<F<0.773$. We give corresponding density estimates. For fixed $\mu>2b$ and any common full-rank period lattice, we also show that every weak limit as $\beta\to\infty$ is a mixture of two translation-invariant full tiling laws. In the horizontal component neighboring rows choose the same dimer parity with probability $1/2+2/\pi^2$. A preference breaking translation symmetry at finite temperature could still vanish in this limit.

### Why it matters

Orientational alignment and positional order are distinct in a liquid crystal [1,2]. In an aligned background the local costs of an isolated vacancy and a transverse dimer are $(\mu+4b)/2$ and $3b$ respectively, by [1, (2.6)–(2.10)]. Once transverse defects are at least as cheap, they can couple adjacent rows on the very scales used to test positional order.

### How an answer can be checked

A proof must establish the classification for all sufficiently large finite $\beta$ for each fixed pair of parameters, including extremality and the quantifier over periods. One disproof would be a fixed pair with additional periodic phases at an unbounded sequence of inverse temperatures, verified by the DLR condition and a separating local observable. Finite tori, a zero-temperature calculation or breakdown of a proof of mixing alone do not settle this. Rigorous infinite-volume estimates need expert or formal verification; the attached programs check finite ingredients.

### Sources

1. Q. He, [Nematic order in monomer-dimer models of Heilmann and Lieb with lateral attraction in dimensions $d\ge2$](https://arxiv.org/pdf/2610.08600v2), 10 October 2026, pp. 2–4, (1.1), §2, §§4–5. The open question is stated on p. 3.
2. O. J. Heilmann and E. H. Lieb, [Lattice models for liquid crystals](https://doi.org/10.1007/BF01009518), Journal of Statistical Physics 20, 679–693 (1979).
3. Q. He, [Extended regime of nematic order in an interacting monomer-dimer model of Heilmann and Lieb](https://arxiv.org/pdf/2511.23437v3), §6, for the analogous issue in a different model.
4. Q. He, [Discotic columnar phase in a three-dimensional monomer-tetramer model of Heilmann and Lieb with side-to-side attraction](https://arxiv.org/pdf/2611.34796v2), 30 November 2026, §1.
