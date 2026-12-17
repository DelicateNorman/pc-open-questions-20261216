# What is the sharp measurement-order constant for the KCBS pentagon at arbitrary rank?

### Field

Quantum foundations — contextuality, sequential measurements and operator inequalities

### Statement

Determine the optimal universal coefficient asked for in [2, §4, item 4].

Let $P_0,\ldots,P_4$ be orthogonal projections ($P_i=P_i^*=P_i^2$) on $\mathbb C^d$, for any finite $d\ge1$, with $P_iP_{i+1}=0$ (indices modulo five). Ranks may differ. Define
$$
 V=\lambda_{\max}\left(\sum_iP_i\right)-2,\qquad
 T_i=\|P_iP_{i+2}-P_{i+2}P_i\|_{\mathrm{op}},\qquad
 M=\max_i T_i T_{i+1}.
$$
Here the norm is the largest singular value. Thus $M$ pairs **crossing** diagonals of the pentagon. Find
$$
 C_*=\inf\{C\ge0:V\le C M\ \text{for every such pentagon}\}.
$$
The inequality includes $M=0$. An exact value or a characterization giving proved upper and lower bounds of arbitrarily small prescribed gap would answer the question. Sharpness may be witnessed by a sequence; no finite-dimensional maximizer is presumed.

### Best known result

Wu [1, v2, 14 December 2026] proved $V\le M$ for rank-one qutrit pentagons, with equality at positive excess for the symmetric example. Conjecture 2 extends coefficient one to all ranks. **That extension is false.** A public note by yinghuochong [2, 27 November 2026] gives a rank-three counterexample in dimension ten with certified ratio above $1.02214$. We independently checked its integer data by exact leading minors. Ma [3, 6 December 2026] gives proofs of the coefficient-one bound for five rays in every finite dimension and for several further classes including dimension four.

We submit two further bounds **for review**:
$$
 1.06787183<C_*\le6.
$$
The lower bound uses a cyclic block Gram matrix of rank ten, with three columns per site. For the upper bound we get $V\lambda(\lambda-1)^2\le12M$ when $\lambda=V+2>2$ by expanding on ten ordered projection products and controlling their residual terms around a cycle. This addresses existence of a finite coefficient in [2]. We found no determination of its optimal value as of 17 December 2026 UTC.

### Why it matters

In a noncontextual assignment at most two cyclically exclusive events can occur. For the binary Lüders measurements associated with the projections, each $T_i$ is the largest total variation change of the joint record under order reversal, with outcomes relabeled into the same order [1, Theorem 1]. The sharp coefficient quantifies how much KCBS violation can be supported by given order effects when higher-dimensional outcome spaces are allowed [1–3].

### How an answer can be checked

A matching upper proof must cover arbitrary complex dimensions and ranks, including vanishing scores. Sharpness needs an attaining example or a family approaching the bound, with certified overlaps, excess and commutator norms. Our rational checker verifies strict lower witnesses via Gram positivity, a Rayleigh quotient and five matrix inequalities. A separate check uses Fourier blocks and cubic root isolation. The upper argument needs proof review; symbolic product checks and finite tests alone cannot certify a universal bound. Restricting the search to cyclic overlaps or rank three would itself require proof.

### Sources

1. Shengjun Wu, [Measurement-order dependence bounds uncertainty, contextuality, entanglement detection, steering, and Bell nonlocality](https://arxiv.org/pdf/2611.24604v2), 14 December 2026, Theorem 1 and §VI.B (Theorem 11 and Conjecture 2).
2. yinghuochong, [A Rank-3 Counterexample in Dimension 10 to the Pentagon Measurement-Order Contextuality Conjecture](https://github.com/kadeee0711/research-notes/blob/be8054fc7e0cb858f7eae83d0d854ee9229ac65c/quantum-information/2026-11-wu-kcbs-pentagon-counterexample/main.pdf), 27 November 2026, Theorem 1 and §4, item 4, p. 6 ([explicit sharp-constant question](https://github.com/kadeee0711/research-notes/blob/be8054fc7e0cb858f7eae83d0d854ee9229ac65c/quantum-information/2026-11-wu-kcbs-pentagon-counterexample/main.tex#L254)). This note refers to v1 of [1].
3. Max Ma, [Commutator bounds for the KCBS pentagon in finite dimension](https://github.com/giugame/kcbs-pentagon-commutator-bound/blob/d1f1ec09959988cb5891472cf7ea39c4bbcc7708/paper/main.pdf), 6 December 2026, Lemma 1 and Theorems A and C.
