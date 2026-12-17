# Where is the finite-size fragmentation transition for randomly glued triangles?

### Origin

Newly posed from my own research

### Field

Statistical mechanics of random surfaces — trivalent maps and real symmetric matrix models

### Statement

For each positive even $n$, take $n$ labelled triangles with distinguished sides. Pair the $3n$ sides perfectly, allowing two sides of the same triangle to pair. For each pair choose one of the two bijections of their endpoints. An outcome specifies the entire matching and all these choices, with no quotient by symmetries. Keep disconnected and nonorientable surfaces. Let $F$ count equivalence classes of corners under all the chosen identifications.

Give each outcome weight $z^F$, $z=c n^{2/3}$, $c>0$, and normalize by the sum of the weights. Let $c_n$ be the unique $c$ for which the probability of $F\ge n$ is $1/2$. Indeed both sides occur and their weight ratio increases strictly from zero to infinity.

Let $x_*$ be the root of $\log x=2(x-1)$ in $(0,1/2)$ and set
$$
 c_*=[9x_*(1-x_*)]^{1/3},\qquad A=\frac{c_*}{9(1-x_*)}.
$$
Logs are natural. **Do there exist a real constant $B$ and real polynomials $P_2,P_3$ of degrees at most 2 and 3 respectively such that, through even sizes,**
$$
 \log(c_n/c_*)=
 \frac{A\log n+B}{n^{1/3}}+
 \frac{P_2(\log n)}{n^{2/3}}+
 \frac{P_3(\log n)}{n}+o(n^{-1})?
$$
If so, determine all coefficients with proof. A negative solution should prove that no such expansion holds. The target is the center to better than one transition width, for **real** weights.

### Best known result

Fyodorov [1, Appendix E] relates the integer-weight partition function to a Gaussian orthogonal ensemble (GOE) moment and conjectures the leading asymptotic for fixed weights. Ji et al. [2, Theorem 1.1] give a two-term expansion on fixed compact sets after normalization. We ask a new question at diverging weights. Bounds on high cumulants of Gaussian matrix polynomials [4] do not supply the two competing weights to relative precision here.

In the attached notes we submit the following results for review. At fixed $0<c<c_*$, let $x$ be the smaller root of $9x(1-x)=c^3$. The fraction of triangles in two-triangle spheres tends in probability to $x$, and the fraction in the largest component tends to $1-x$. For $c>c_*$ the sphere-pair fraction tends to one. We obtain
$$
 \log(c_n/c_*)=A n^{-1/3}\log n+O(n^{-1/3})
$$
and at $c=c_n e^{s/n}$ for fixed real $s$, the probability of $F\ge n$ tends to $1/(1+e^{-3(1-x_*)s/2})$. Thus even the undetermined $B$ term could move the center by many widths.

### What has been tried

We isolated connected cumulants using GOE tridiagonalization [3]. A bound on the product of two neighboring off-diagonal entries near a rank-one matrix controls the logarithmic shift; an independent two-site restriction gives a matching lower estimate. Both lose order $n^{2/3}$ in log weight. Four-triangle components already enter the small-component bound at this order. Rounding the weight to a matrix dimension also loses precision: a unit step in $z$ exceeds the critical width in $z$. Exact interpolation and rational brackets through selected sizes up to 80 do not determine the missing terms.

### Why it matters

This tests where a gas of microscopic surfaces overtakes a phase with a macroscopic surface in the map sum of a real matrix Airy model [1]. In this window a displacement of order $1/n$ in log fugacity changes the phase probabilities by order one.

### How an answer can be checked

For a proposed expansion, set $c$ equal to $c_*$ times the exponential of its explicit terms. By the width law and monotonicity, the requested error is equivalent to the log ratio of the weight sums for $F\ge n$ and $F<n$ tending to zero there. A proof must cover all even sizes asymptotically. The attached checker verifies rational brackets for the finite unscaled center $z_n=n^{2/3}c_n$ using integer arithmetic. Asymptotic error control requires expert review.

### Sources

1. Y. V. Fyodorov, [The N-channel white-noise Schrödinger operator in all three Dyson classes, I](https://arxiv.org/pdf/2611.21067v1), 16 November 2026, Appendix E, in particular (E4) and p. 69.
2. J. Ji, R. Li, G.-L. Zhou and W. Liu, [Vertex counts in random twisted triangle gluings](https://doi.org/10.5281/zenodo.25154526), 13 December 2026, Theorem 1.1, Lemma 2.1 and §§6.3–6.4.
3. I. Dumitriu and A. Edelman, [Matrix Models for Beta Ensembles](https://arxiv.org/pdf/math-ph/0206043), 2002, Theorem 2.1 (rescale the matrix by $\sqrt 2$).
4. Z. Bao and D. Muñoz George, [Ultra high order cumulants and quantitative CLT for polynomials in Random Matrices](https://arxiv.org/pdf/2411.11341v2), 7 November 2025, Theorems 1.4 and 1.8.
