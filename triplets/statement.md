# Can the GHZ dimension grow without bound if one wrong photon count assignment must never produce a false acceptance?

### Origin

Newly posed from my own research

### Field

Quantum optics — triplet sources, photon counting and entanglement generation

### Statement

Consider the following idealized source model, with a requirement on the reported photon counts. There are three disjoint groups $A,B,C$ of $m\ge2$ output paths each. Each coherent source is assigned a different triple in $A\times B\times C$. It emits either nothing or one photon in each of its three paths. All emitted photons of a source carry its fixed internal label in $\{1,\ldots,d\}$. For each label $i$, the set $M_i$ of its sources partitions all $3m$ paths, so $|M_i|=m$. There are no other sources.

In the absence of errors we postselect one count per path, ignoring labels. Require the only accepted selections to be the $M_i$. With identical emission and vacuum amplitudes across sources, both nonzero, the normalized projected state is then the Greenberger–Horne–Zeilinger state
$$
 d^{-1/2}\sum_{i=1}^d |i\rangle^{\otimes 3m}
$$
in the product-of-sources model [1]. Each prescribed selection has the same amplitude.

Now allow a single readout error that moves one reported count from an occupied path to any other path. No selection outside the prescribed ones may pass the count test even with one such error. This is a condition on false acceptance, not recovery of corrupted events. Since the total count is conserved, it suffices to consider exactly $m$ emitting sources.

Equivalently call the network robust if for every $m$-element subset $F$ of the $dm$ sources,
$$
 F\notin\{M_1,\ldots,M_d\}
 \quad\Longrightarrow\quad
 \left|\bigcup_{e\in F} e\right|\le 3m-2 .
$$
Indeed, exactly one empty path implies precisely one doubled path, and moving a count between them suffices.

**Do robust networks exist for arbitrarily large $d$, allowing $m$ to grow?** A negative answer requires an absolute upper bound on $d$ independent of $m$.

### Best known result

Li and Liu [1] prove unbounded dimension without this error condition by constructing hypergraphs whose prescribed perfect matchings are their only ones. Their Theorem 3.1 gives at least $(m/128)^{2/7}$ labels for three groups. They also study linear examples, where no two triples share more than one path. We found no unboundedness theorem or universal dimension cap under the extra count condition.

We submit for review: robustness implies linearity and hence $d\le m$. The six-label seed in [1, S4.1] at $m=13$ is robust. A sufficient condition on the interface in their grafting construction gives robust $d=4$ for all $m\ge85$. The number two in the bound on empty paths is sharp for $d\ge2$: replacing one source of a prescribed selection by another source sharing a path leaves just two paths empty in a linear system.

### What has been tried

We tested the linear eight- and twelve-label networks on 24 and 117 paths in [1]. In each, changing only three sources can give one empty and one doubled path. Even robustness of every pair of labels does not suffice: a three-label graft on 21 paths has just one single-error failure, using all three labels. Assigning injective charges in each group so every edge sums to zero prevents single defects, but it need not rule out mixed perfect matchings. The grafts we can control increase path count at fixed dimension.

### Why it matters

A single wrongly assigned count can convert a rejected mixed-label event into a valid-looking record. The question tests whether the unbounded dimension possible with ideal triplet sources survives a worst-case readout constraint, without adding heralds or resolving the internal labels.

### How an answer can be checked

For a construction, prove unbounded dimension and certify the occupancy condition for all selections. It is enough to test matchings of $m-1$ sources: if any source contains two of their three remaining paths, adding that source must give a prescribed matching. An upper bound must cover arbitrary triples satisfying the statement, not just modular designs. The materials include exact finite verifiers using projections and partial matchings. Finite cases alone do not decide unboundedness.

### Sources

1. H. Li and X. Liu, [Unbounded GHZ dimension from fixed-order multiphoton sources](https://arxiv.org/pdf/2611.32673v1), November 2026, §2, Proposition 2.1, Theorem 3.1 and Supplement S2–S7. The optical model, ideal result, six-label additive seed and grafting operation are theirs.
2. [Li–Liu supplementary data](https://github.com/xliu2022/xliu2022.github.io/blob/1fa53f858121889bf3fef00c86e52ab27573a257/GHZ_supplementary_data/certificates.md), especially the order-eight Latin square from Wanless's catalogue and the three-sheet linear lift.
3. A. P. Kazemi and B. Pahlavsay, [Quasi-transversal in Latin Squares](https://arxiv.org/pdf/1808.05213v1), Definition 1, for a related surplus configuration.
4. D. Best, T. Marbach, R. J. Stones and I. M. Wanless, [Covers and partial transversals of Latin squares](https://arxiv.org/pdf/1712.02460v1), §§1–2, for related covering and deficit notions.
