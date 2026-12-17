# Can a finite reversible chain attain the optimal fluctuation level for two relaxation modes in any polygon?

### Field

Statistical mechanics — equilibrium fluctuations, relaxation and reversible kinetic models

### Statement

This is Aznagulov's finite realizability problem [1, Definition 8.2]. Fix a compact convex polygon $P\subset\mathbb R^2$ with the origin in its interior, and a rate ratio $\rho>1$.

A model consists of finitely many distinct sites $x_i=(u_i,v_i)\in P$, probabilities $p_i>0$ summing to one, and finite conductances $J_{ij}=J_{ji}\ge0$ for $i\ne j$. Require at every site
$$
 \sum_{j\ne i} J_{ij}(x_i-x_j)=p_i(u_i,\rho v_i).
$$
Thus a continuous-time Markov chain with jump rates $J_{ij}/p_i$ has detailed balance with stationary law $p$. Starting at each site, the conditional means of its two coordinates at time $t$ are exactly $e^{-t}u_i$ and $e^{-\rho t}v_i$. Reducible chains are allowed. Neither the number of states nor the rates have an a priori cap.

The means vanish in stationarity. Write
$$
 A=\sum_i p_i u_i^2,\qquad B=\sum_i p_i v_i^2,\qquad
 s_W(P,\rho)=\sup_{\text{finite models}}\min(A,B).
$$
For every $P,\rho$ as above, is there a finite model with $\min(A,B)=s_W(P,\rho)$? The number of states may depend on both inputs; the sites need not belong to any proposed finite list.

### Best known result

The November 2026 preprint [1] proves attainment at each fixed state cap (Theorem 6.2), and unrestricted finite attainment for rate ratios sufficiently close to one, for reflection symmetry under $(u,v)\mapsto(u,-v)$, and for a class with affine vertical midline (Appendix C). Theorem 8.4 reports exact certificates for 381 polygon–rate pairs. Nonattainment is possible with curved confinement (§3). Section 10 leaves polygons open. A subsequent research manuscript [2] reports six-site approximation with error $O_P(1/\rho)$ as $\rho\to\infty$; this does not imply exact attainment at a fixed ratio.

In our attached partial results for review, if a sequence of models has stationary laws converging weakly to a measure supported on two supporting lines, a finite model can match the first and second moments of that measure. In particular, finite attainment follows whenever $s_W$ equals the maximum of the same objective over all probability measures on $P$ satisfying only $\mathbb E u=\mathbb E v=\mathbb E uv=0$. There can be a strict gap to that moment bound [1, Theorem 8.3]. We found no resolution of the general question as of 17 December 2026 UTC.

### Why it matters

The two stationary autocorrelations are $Ae^{-t}$ and $Be^{-\rho t}$. The question asks whether a finite kinetic model can capture the largest simultaneous amplitudes compatible with the observed range and exact relaxation laws [1, §§1–2, 9].

### How an answer can be checked

A positive solution needs finite attainment for arbitrary input, with nonnegative rates and detailed balance, not merely matching low moments. A negative solution could give one polygon and rate with a limiting value approached by finite models but ruled out at every finite size. Explicit finite models can be checked by the displayed identities. A failed search on a fixed site set does not disprove attainment.

### Sources

1. M. Aznagulov, [How many states does an exact relaxation model need? Sharp state complexity and geometric obstructions for reversible chains](https://arxiv.org/pdf/2611.27406v1), 20 November 2026, especially §§1.3, 2, 8 and the open questions on p. 21.
2. [Sharp high-rate compression in polygonal reversible two-mode designs](https://github.com/Logic1311/reversible-high-rate-compression/blob/8f2713ec7fde25343775a94fe7b6b31831c9e7ff/manuscript.pdf), research manuscript dated 26 November 2026, Theorem 1 (authorship unverified).
