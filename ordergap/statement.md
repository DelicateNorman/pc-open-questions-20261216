# How much of the leading thermal entropy shift can ordering cancel at a multiscalar fixed point?

### Origin

Newly posed from my own research

### Field

Quantum field theory — thermal ordering, scalar fixed points and the epsilon expansion

### Statement

Consider the one-loop problem for $N$ real scalars in $4-\epsilon$ dimensions [1]. Divide the quartic coupling of [1, Eq. (S43)] by $\epsilon$. Let $\mathcal F_N$ consist of all nonzero real fully symmetric four-tensors $G$ satisfying
$$
 G_{ijkl}=G_{ijab}G_{abkl}+G_{ikab}G_{abjl}+G_{ilab}G_{abjk}.
$$
Repeated indices are summed from 1 to $N$. Define
$$
 B_{ij}=G_{ijkk},\qquad L=\operatorname{tr}B,\qquad
 U(x)=B_{ij}x_i x_j+2G_{ijkl}x_i x_j x_k x_l,
 \qquad Q(G)=-\frac{24}{L}\min_{x\in\mathbb R^N}U(x).
$$
Here $L>0$, the minimum exists, and $Q=0$ if $B$ is positive semidefinite. In the ordered case, $Q$ measures the fraction of the leading interaction correction to the thermal entropy coefficient canceled by the condensate [1, Eqs. (S49)–(S50)].

**Is the following sharp asymptotic bound true?**
$$
 \gamma_*:=\liminf_{N\to\infty}\ \inf_{G\in\mathcal F_N} N[1-Q(G)]
 \ \stackrel{?}{=}\ 24+\frac{32\sqrt6}{3}.
$$
Allow decoupled sectors and free fields. Impose no symmetry beyond tensor symmetry, no infrared attraction condition, and no requirement of continuation beyond one loop. Take the leading coefficient at fixed $N$ before sending $N$ to infinity.

### Best known result

Herzog and Stergiou [1] give $1-Q=78/n+O(n^{-2})$ for an ordered $O(1)\times O(n)$ model with $N=n+1$. Chai et al. [2] analyze the negative mixed coupling branch with both ranks growing. We found no sharp asymptotic optimization of $1-Q$ over general fixed points.

We submit for review:

* For every $G$, $N(1-Q)\ge 6N/(N+8)$.
* In the two-block family, taking the smaller rank to be $\lfloor(27/50-19\sqrt6/100)N\rfloor$ gives actual fixed points for all sufficiently large $N$ with $N(1-Q)\to24+32\sqrt6/3\simeq50.12789$.
* This value is optimal among sequences for which the second largest **absolute** eigenvalue of $Z\mapsto G_{ijkl}Z_{kl}$ on real symmetric matrices tends to zero, counting multiplicities. The restriction concerns the coupling operator, not the thermal mass matrix.

### What has been tried

For a minimizing direction $v$ of unit norm in the ordered case, set $V_{ij}=G_{ijkl}v_kv_l$, $\tau=-v^tBv/\|V\|_F^2$, $R_{ij}=G_{iabc}G_{jabc}$. We obtain
$$
 L(1-Q)=2\|G\|_F^2+4\tau v^t Rv+\|B+\tau V\|_F^2.
$$
The first term gives the general bound via the partial trace. With only one surviving operator eigenvalue and bounded scaled gap we can pass to a subsequence on which all nonzero eigenvalues of the associated unit Frobenius eigenmatrix, rescaled by $\sqrt N$, approach a common two-point set. This controls the other two terms. With several surviving modes, we have no reduction to a single eigenmatrix. Numerical tests of three orthogonal blocks near rank-two projectors found no improvement, but do not classify those branches.

### Why it matters

In the normalization of [1], the coefficient of $\epsilon$ in the free-normalized ratio of thermal entropy density coefficient to stress-tensor two-point coefficient is $-5L(1-Q)/(4N)$. A sharp bound would tell us how closely ordering can undo the symmetric-saddle shift, even when the interaction remains nonzero. This asks about a fractional cancellation at one loop, not the three-dimensional envelope conjecture.

### How an answer can be checked

A positive answer needs a matching universal lower bound up to $o(1)$ and verification of attainability. A negative answer could exhibit a sequence of exact fixed points with $N\to\infty$ and scaled gap bounded strictly below the target by a fixed margin. For this it suffices to evaluate $U$ at explicit trial condensates, since minimizing can only decrease the gap. One small rank below the target does not refute the limit. The linked checker certifies rational brackets for finite two-block examples.

### Sources

1. C. P. Herzog and A. Stergiou, [The Free Scalar as a Thermal Envelope for Three-Dimensional CFTs](https://arxiv.org/pdf/2610.33179v2), Supplement, Eqs. (S43)–(S53). The normalization, cancellation fraction and single-scalar comparison are theirs.
2. N. Chai et al., [Thermal Order in Conformal Theories](https://arxiv.org/pdf/2005.03676v3), Eqs. (3.6)–(3.9) and (3.26)–(3.31), for the two-block fixed points and thermal saddle.
3. M. Hogervorst and C. Toldo, [Bounds on multiscalar CFTs in the epsilon expansion](https://arxiv.org/pdf/2010.16222v3), §3, for norm and trace constraints, including Eq. (3.3).
4. Y. Kusuki and Y. Tang, [Entanglement Bounds on Cardy Growth in Higher Dimensions](https://arxiv.org/pdf/2610.37449v2), Eq. (S34), for a related Gaussian positivity argument.
5. M. Smolkin and L. Yung, [Thermal Order in the Biconical Model](https://arxiv.org/pdf/2608.02720v1), for the large-rank analysis beyond the leading epsilon expansion.
