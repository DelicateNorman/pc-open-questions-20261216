# Sharp error prefactor for a collective qubit test against a cap of states

### Origin

Newly posed from my own research

### Field

Quantum information — composite quantum hypothesis testing

### Statement

A source produces $n$ independent copies of a single qubit state. Under the null the state is $\rho=(I+0.9X)/2$, where $X$ exchanges the computational basis vectors $|0\rangle,|1\rangle$. Under the alternative the state may be any member of the cap
$$
 \mathcal C=\{\sigma\in\mathbb C^{2\times2}:\sigma\succeq0,\ \operatorname{Tr}\sigma=1,\ \langle0|\sigma|0\rangle\ge19/20\}.
$$
The same unknown $\sigma$ is used for every copy. The tester can perform an arbitrary joint binary measurement on $(\mathbb C^2)^{\otimes n}$. With $M$ the effect for accepting the null, define
$$
 \beta_n=\min_{0\preceq M\preceq I,\ \operatorname{Tr}(M\rho^{\otimes n})\ge1/2}
 \ \max_{\sigma\in\mathcal C}\operatorname{Tr}(M\sigma^{\otimes n}),\qquad
 h_n=(\sqrt{19}/10)^n .
$$

**Does $n\beta_n/h_n$ converge through positive even $n$?** If so, determine the limit, either exactly or by a characterization allowing certified evaluation to arbitrary precision. Otherwise prove nonconvergence. The even subsequence fixes the count lattice at the median. Bounds up to constant factors or a sequence of finite optimization problems alone do not settle the question.

### Best known result

Ng [1, §VIII] gives this state and cap as a quantum bandit example. His Open Problem 1 asks about the leading logarithmic pull coefficient with quantum memory. We give a proposed argument for that coefficient in the materials. Here we ask a separate question about the error at fixed power. Composite Stein results [2, 3] concern exponents. The third-order estimate of [4] gives a half-logarithmic correction with bounded remainder for a fixed pair under its hypotheses; it does not optimize one effect against a continuum of alternatives.

We submit for review
$$
 \frac{9}{38\pi}\le\liminf_{n\ {\rm even}}\frac{n\beta_n}{h_n}
 \le\limsup_{n\ {\rm even}}\frac{n\beta_n}{h_n}<\infty .
$$
In contrast the optimum using only computational-basis observations is asymptotic to $(5/9)\sqrt{2/\pi}\,h_n/\sqrt n$. We found no sharp prefactor for the joint test.

### What has been tried

A shared random phase on a tilted null state gives an alternative mixture diagonal in the total count, retaining coherence within each count. A weighted Cauchy–Schwarz bound then gives the lower estimate. For the upper estimate we split into total-spin sectors and project onto a subspace where amplitudes near the count threshold are predicted by polynomial extrapolation from lower counts. This keeps the null acceptance high while suppressing every alternative. The phase average does not bound the worst case from above, and the projection construction loses constants both in the extrapolation and when summing amplitudes. At two copies we certify $\beta_2$ within $10^{-38}$ by a different construction using two conjugate alternatives.

### Why it matters

The reward measurement in [1] can attain the leading testing exponent even when the state has coherence in that basis. The prefactor would quantify how much a joint detector can exploit this coherence beyond the exponent, when it must work without knowing the alternative's phase or purity.

### How an answer can be checked

Give matching bounds for the stated minimax value or separate two subsequences rigorously. An upper construction must verify null power and control all states in the cap uniformly; a converse must allow arbitrary effects. A proposed limiting optimization needs a proof of passage to the limit and certified errors if evaluated numerically. Our rational checker and independent tensor calculation give a finite benchmark, not a test of convergence.

### Sources

1. S. H. Ng, [The Single-Copy Quantum Bandit Is Classical: An Exact Spectral Collapse](https://arxiv.org/pdf/2609.40339v1), 30 September 2026, §§II, V–VIII, especially Theorem 3, Open Problem 1, Remark 6 and the numerical instance.
2. M. Berta, F. G. S. L. Brandão and C. Hirche, [On Composite Quantum Hypothesis Testing](https://arxiv.org/pdf/1709.07268v2), Theorem 1.1 with its support assumption, and pinching inequality (46).
3. L. Lami, [Generalised quantum Sanov theorem revisited](https://arxiv.org/pdf/2510.06340v1), Theorem 3.
4. A. Grootveld and M. M. Wilde, [Attaining the limits of quantum hypothesis testing: Optimal errors up to constant factors](https://arxiv.org/pdf/2612.22836v1), 14 December 2026, Theorem 2.1, Corollary 2.2 and §3.1.
