# Must every pair in a finite 3D Lennard–Jones ground state have negative interaction energy?

### Field

Statistical mechanics and chemical physics — finite clusters, ground states and crystallization

### Statement

Settle the strict separation conjecture of Michael K.-H. Kiessling and David J. Wales [1, abstract and §4].

Let $N\ge2$ be any integer. For distinct points $x_1,\ldots,x_N\in\mathbb R^3$ define
$$
 E_N(x)=\sum_{1\le i<j\le N} V(|x_i-x_j|),
 \qquad V(r)=r^{-12}-r^{-6}.
$$
Use Euclidean distance, free space, identical particles, no cutoff and no external field. A ground state is a global minimizer of $E_N$ over this entire configuration space. The finite zero of the potential is one, and the isolated pair minimizes at $2^{1/6}$.

**Prove or disprove** that for every such $N$ and every ground state $x$,
$$
 d(x):=\min_{i<j}|x_i-x_j|>1 .
$$
Equivalently, must every pair in every finite ground state have strictly negative interaction energy? Equality at one would refute this version. The displayed conjecture (12) in §2.3 of the preprint [1] uses the weaker $\ge1$; here the target is the strict wording of its abstract and conclusion. No size-independent positive margin above one is required.

### Best known result

Kiessling and Wales [1, 2025] give the upper bound $d\le2^{1/6}$ by the virial identity. Among their **numerical candidates** through $N=1000$, the smallest observed value is about 1.01361 at $N=923$. Yuhjtman [2, 2015, Corollary 3.3] proves $d>0.684\cdot 2^{1/6}$ after converting from units of the pair minimum. Lee and Lim [3, 15 December 2026] report a uniform strict bound of 0.8467 in the units here and explicitly leave the bound of one open. We checked their posted abstract, not the full proof. We found no resolution as of 17 December 2026 UTC.

Our attached partial result for review is **$d>17/20$ for all finite $N$**. It uses the energy cost of reinserting a particle with two contacts, the forces at both members of a closest pair, and a packing bound averaged over 161 pairs of circles. An exterior integral handles arbitrarily many distant particles. We include an integer covering certificate and a proof of its reduction. This argument does not use the 0.8467 estimate as an input.

### Why it matters

A uniform separation theorem removes an entire region of configuration space from global searches [1,3]. The proposed threshold is the point where the pair energy changes sign. It would constrain even the most compressed bond without assuming any particular crystal structure.

### How an answer can be checked

A proof must handle all sizes and all global minimizers, without assuming lattice order. For a computer-assisted exclusion, provide the analytic reduction, a finite certificate and a verifier that controls continuum gaps and tails. One disproof route is to exhibit a finite configuration with $d\le1$ and certify that its energy is a global lower bound at that size. Squared distances permit exact rational functions and Euclidean realizability tests. A local minimum, a list of best-known energies or a sequence with $d\downarrow1$ from above does not refute the claim. The attached checker verifies the sufficient inequalities at 0.85 only; the analytic argument requires proof review.

### Sources

1. M. K.-H. Kiessling and D. J. Wales, [A note on the minimal pairwise distance in optimal Lennard-Jones N-body clusters](https://doi.org/10.1080/00268976.2025.2590148), Molecular Physics, online 25 November 2025. [Preprint](https://arxiv.org/pdf/2511.15008v1), abstract, §§2.1–2.3 and 4.
2. S. A. Yuhjtman, [A sensible estimate for the stability constant of the Lennard-Jones potential](https://arxiv.org/pdf/1501.05248v2), 2015, §§2–3.
3. S. H. Lee and J. Lim, [Moving both ends of a closest pair: a uniform 0.8467σ separation bound for finite Lennard–Jones ground states](https://doi.org/10.26434/chemrxiv.15014042/v1), ChemRxiv preprint, 15 December 2026, [abstract metadata](https://api.crossref.org/works/10.26434/chemrxiv.15014042/v1).
