# Do weighted simple cycles control the correction to Pauling's ice entropy on regular networks?

### Field

Statistical mechanics — ice models, local constraints and residual entropy

### Statement

Resolve Conjecture C of Srimani, Verstraëte and Yang [1, p. 5].

Fix an even integer $d\ge4$. Let $G$ be any finite undirected $d$-regular graph on $n\ge1$ vertices, allowing loops and multiple edges. Edge copies are distinct. A loop has two incidences at its vertex, contributes two to its degree and can be oriented in two ways according to which end is the tail. Let $\varepsilon(G)$ count orientations with exactly $d/2$ incoming and $d/2$ outgoing incidences at every vertex. Every allowed orientation has equal weight.

Let $a_j(G)$ count simple cycles of length $j$, up to rotation and reversal. Count each loop once, each pair of parallel edges between distinct vertices once, and for $j\ge3$ require distinct vertices and specify the edge copies. Put
$$
 S_d(n)=2^{-dn/2}\binom d{d/2}^{n},\qquad
 L(G)=\sum_{j=1}^n\frac{a_j(G)}{(d-1)^j},\qquad
 F(G)=\log\frac{\varepsilon(G)}{S_d(n)}
$$
with natural logarithm. **Is there for each fixed $d$ a finite $c_d$ such that $F(G)\le c_d L(G)$ for every $G$ as above?** The constant may depend on degree, but not on size, connectedness, or shortest cycle length.

### Best known result

Srimani, Verstraëte and Yang [1, Theorem 1.1, November 2026] prove the other direction:
$$
 F(G)\ge(d-1)\log(d/(d-1))\,L(G).
$$
Their circuit identity (2.2) uses random local pairings, whose closed trails can revisit vertices. A bound on typical graphs, on one lattice, or in the growing-degree setting [2] does not give this uniform estimate. Zhu [3] studies the distinct lower-bound Conjecture A and free-end correlations, explicitly separating Conjecture C. We found no resolution as of 17 December 2026 UTC.

We submit a reduction for review: at fixed $d$ it suffices to establish the upper bound for simple four-edge-connected graphs of girth at least $g$, for any one fixed $g\ge3$. Here every nontrivial cut must have at least four edges and girth means shortest cycle length. We also obtain $c_4\ge9\log(4/3)$ from doubled cycles, a weaker size-dependent upper estimate and an extension of the lower correction to unequal even degrees. We do not have the uniform upper bound in the reduced class.

### Why it matters

The residual entropy per site in units of Boltzmann's constant is $\log\varepsilon(G)/n$. Pauling's independent-site estimate gives $\log S_d(n)/n$ [1,4]. The proposed comparison would estimate the error within degree-dependent factors from simple loops alone, even in networks with long cycles and correlated local constraints.

### How an answer can be checked

A positive solution must control the ratio uniformly, including the regime $L(G)/n\to0$. A negative solution needs a fixed degree and a family with $F(G)/L(G)$ unbounded. A single graph can only rule out proposed values of $c_d$. The attached program checks such finite lower witnesses by exact orientation counts, weighted cycle enumeration and rational bounds for logarithms. The structural reduction and any uniform comparison need mathematical review.

### Sources

1. S. Srimani, J. Verstraëte and J. Yang, [Counting Eulerian Orientations in Regular Graphs](https://arxiv.org/pdf/2611.29726v1), 22 November 2026, Theorems 1.1–1.2, Conjecture C, §§2 and 7.
2. M. Hasheminezhad, M. Isaev, B. D. McKay and R.-R. Zhang, [On Pauling's residual entropy estimate for regular graphs with growing degree](https://arxiv.org/pdf/2509.20671v2), 5 November 2025, §§1–2.
3. V. Zhu, [A uniform lower bound for Eulerian orientations](https://github.com/vzhu08/math-results/blob/5e881c951676b5a1e6c3ce42dd178ea144d8d50c/results/eulerian-orientations/CONJECTURE-A.md), 17 December 2026, and [Correlations at unpaired ends of an Eulerian graph](https://github.com/vzhu08/math-results/blob/5e881c951676b5a1e6c3ce42dd178ea144d8d50c/results/eulerian-orientations/PORTS.md#L143), 14 December 2026.
4. M. Isaev, B. D. McKay and R.-R. Zhang, [Correlation between residual entropy and spanning tree entropy of ice-type models on graphs](https://arxiv.org/pdf/2409.04989v2), 6 March 2025, §§1–2.
