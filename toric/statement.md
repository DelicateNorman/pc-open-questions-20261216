# Must the number of cubic Picard–Fuchs generators for a toric Calabi–Yau threefold be zero or maximal?

### Field

String theory — periods, mirror symmetry and four-dimensional effective couplings

### Statement

Consider Kotlewski and Stepniczka's Conjecture 3 [1, §5.3]. Take the full $n=h^{2,1}(X)$ parameter Batyrev family of Calabi–Yau threefold hypersurfaces $X$ from a four-dimensional reflexive polytope, with favorable mirror $\check X$: the restrictions of ambient toric divisor classes span $H^2(\check X,\mathbb C)$. Use the generic smooth locus, taking crepant resolutions as needed. In toric coordinates $z_1,\ldots,z_n$ let $K=\mathbb C(z_1,\ldots,z_n)$ and $\theta_i=z_i\partial_{z_i}$.

In the differential operator ring with coefficients in $K$, let $I$ be the left ideal annihilating all periods of a nonzero rational choice of holomorphic three-form. Order counts derivatives only. Call a finite generating set **filtered** if every $L\in I$ of order at most $d$ is a sum of left multiples $A_s s$ of its members with $\operatorname{ord} A_s+\operatorname{ord}s\le d$. Let $N_3$ be the minimum number of members of order exactly three in such a set.

Prove or disprove that for every such family with $n\ge3$,
$$
 N_3\in\{0,n-1\}.
$$

Equivalently, let $V$ have basis the commuting principal symbols of the $\theta_i$. Write $Q\subset\operatorname{Sym}^2 V$ for the span over $K$ of the order-two principal symbols of $I$. Then [1, Lemma 6 and §2.4]
$$
 \dim Q=\binom n2,\qquad N_3=\binom{n+2}3-1-\dim_K(VQ).
$$
Here $VQ$ is spanned by products of a linear form with an element of $Q$. Use the rank over the function field, not the rank at the large complex structure limit.

### Best known result

Kotlewski and Stepniczka [1, December 2026, Tables 1 and 4] prove the filtered count formula. They report the dichotomy through $n=5$, with 16,381 zero, 223 five and four undetermined counts at $n=6$, a sample of 94 classes at seven, and one example at eight. The low-dimensional cases $n=1,2$ are settled in [1]. No general proof or toric counterexample was found in our search as of 16 December 2026.

For review, our notes identify $N_3+1$ with the dimension of the center [3] of the Yukawa cubic, prove $N_3\le n-1$ and exclude $n-2$ for $n\ge3$. Our computation from the vertices in [2] gives **16,381 zero and 227 five** across all 16,608 listed six-parameter classes. It uses toric residues [4] and does not reconstruct full differential ideals. The general question remains open.

### Why it matters

Periods control vector-multiplet couplings in four-dimensional type IIB compactifications [1,4]. This question asks whether the quadratic differential constraints on these periods already account for all cubic constraints or whether the maximal number of new ones is needed.

### How an answer can be checked

A counterexample needs a specified family, verification of favorability and the moduli count, and a generic rank calculation proving $0<N_3<n-1$. One can supply certified quadratic symbols [1, §3] or a certified rational Yukawa tensor [4]. The accompanying algebra checker can test a proposed tensor after clearing denominators; the geometric identification must be verified separately. Rank at a single point, the classical intersection form on its own, and an abstract cubic with no family do not suffice. A proof must cover every eligible family.

### Sources

1. S. Kotlewski and M. Stepniczka, [Picard–Fuchs Ideals from Mirror Symmetry: An Algorithm for Multiparameter Calabi–Yau Threefolds](https://arxiv.org/pdf/2612.23426v1), §§2–3, §5.3 Conjecture 3, Appendix A.5.
2. M. Stepniczka and S. Kotlewski, [toricpf 1.0.0 data](https://doi.org/10.5281/zenodo.24211100), 2026, six-parameter class file.
3. H.-L. Huang, H. Lu, Y. Ye and C. Zhang, [On centers and direct sum decompositions of higher degree forms](https://arxiv.org/pdf/2009.12014v2), §2.
4. V. V. Batyrev and E. N. Materov, [Toric Residues and Mirror Symmetry](https://arxiv.org/pdf/math/0203216v2), §2 and Theorem 9.7.
