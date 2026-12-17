# A collective measurement with false acceptance O(h/n)

Here $h=(\sqrt{19}/10)^n$, $n$ is even, and the [null](statement.md) can more generally be $\rho=(I+rX)/2$ at any fixed $0<r\le1$. All constants can depend on $r$. We write $m=\#0-n/2$. The strategy is to accept a subspace inside the usual count test. Near the cut it keeps only amplitudes predictable from well inside the acceptance region. This makes every diagonal entry there small, against **all** cap alternatives at once.

## Spin blocks

By qubit Schur–Weyl decomposition, the action of $A^{\otimes n}$ on a spin-$j$ block, suppressing its multiplicity space, is
$$
 (\det A)^{n/2-j}\operatorname{Sym}^{2j}(A),
 \qquad j=0,1,\ldots,n/2 .
$$
Here the symmetric power is the restriction to symmetric tensors. This follows from the two-row polynomial representation with row lengths $n/2+j,n/2-j$ (the determinant accounts for the two-box columns); singular matrices follow by continuity. The count coordinate is still $m$, with the normalized symmetric basis of $j+m$ zeros and $j-m$ ones. All our effects act identically on each multiplicity copy.

Retain only $j\ge rn/4$. The omitted probability under the null is exponentially small: a measurement of total $X$-spin cannot exceed $j$ in each block, but its unconditioned value is a sum of independent $\pm 1/2$ variables of mean $r/2$. Apply Hoeffding's inequality. In each retained block of positive mass the conditional state is
$$
 R_j=Z_j^{-1}\sum_{l=0}^{2j} q^l |u_l\rangle\langle u_l|,\qquad
 q=(1-r)/(1+r),\qquad Z_j=\sum_{l=0}^{2j} q^l ,
$$
where $u_l$ is the normalized symmetric vector with $l$ minus states in the $X$ basis. This includes $q=0$ by putting all mass on $u_0$.

Two properties of these modes will be useful.

* Their components have the form $u_l(m)=a_m p_l(m)$, with $a_m=2^{-j}\sqrt{\binom{2j}{j+m}}$ and $p_l$ of degree at most $l$. Expanding the $l$ minus factors gives the polynomial
$$
 \binom{2j}{l}^{-1/2}
 \sum_b(-1)^b\binom{j-m}{b}\binom{j+m}{l-b}
$$
by counting the minus factors placed at ones. For $|m|\le 2\sqrt j$, $a_m$ is between positive constant multiples of $j^{-1/4}$ uniformly for large $j$ by Stirling's formula.
* Fix $q<q'<1$. If $R_j^{>d}$ is the unnormalized tail in the normalized state (omit $l\le d$, do not renormalize), then
$$
 \|R_j^{>d}\|\le q^{d+1},\qquad
 (R_j^{>d})_{mm}\le C(q/q')^{d+1}/\sqrt j .
$$
For the second bound dominate the weights by $(q/q')^{d+1}(q')^l$. The resulting operator without that prefactor is the symmetric power of the symmetric stochastic matrix with eigenvalues $1,q'$ and eigenvectors plus and minus. Its diagonal at $m$ is the probability of returning to the same count when each of the $2j$ bits flips independently with probability $(1-q')/2$. Indeed expand the two normalized symmetric vectors in the standard basis; every starting word at that count has the same return probability. One of the two initial bit populations has size at least $j$; convolving its binomial law with the other does not increase its maximum atom, at most $C/\sqrt j$ by Stirling. This proves the bound without needing pointwise asymptotics for high-degree polynomials.

## Predicting a strip of counts

Fix an integer $b\ge0$ independent of $n$ to be chosen later. In a retained block set
$$
 D=\lceil\log n\rceil,\qquad
 A=\{m:m\le b-D\},\qquad B=\{b-s:0\le s<D\},
$$
intersecting with the spin range. For large $n$ all of $B$ is in range. For each $s$ there is a row $l_s$ acting on $A$ such that
$$
 l_s (u_k|_A)=u_k(b-s)\quad(0\le k\le s),\qquad
 \|l_s\|^2\le C(s+1)^2/\sqrt j.
$$
The constant is independent of $b$ (the minimum size needed may depend on $b$).

To see this, use the integer interval $[b-D-\lfloor\sqrt j\rfloor,b-D]$ of length $d_0=\lfloor\sqrt j\rfloor$. For polynomials $p$ of degree at most $s$ let $S$ be the supremum on the **real** interval. By Markov's polynomial inequality the derivative is bounded there by $2(s+1)^2 S/d_0$. Thus at least $c d_0/(s+1)^2$ grid points have modulus at least $S/2$ for large $n$; follow the longer side from a maximizer. Also $|p(b-s)|\le 2S$ for large $n$: iterating the same derivative bound and using the Taylor expansion at the right endpoint gives a factor at most $\exp(2D(s+1)^2/d_0)$. This tends to 1 uniformly in the strip. One may apply the real inequalities after taking a phased real part. Weighting by $a_m$ changes the evaluation-to-grid norm ratio by only a bounded factor since this interval and the strip lie in $|m|\le2\sqrt j$ eventually. Extend evaluation on the weighted polynomial space by zero on its orthogonal complement and ignore all other coordinates. This gives the required row.

## Projection and null power

Stack the rows into $L:A\to B$, identifying each index set with its coordinate space. Accept using the orthogonal projection $M_j$ onto the graph
$$
 \{(v,Lv,0):v\in A\}
$$
in the decomposition into $A,B$ and counts above $b$. For each $u_k$ we can approximate its restriction to $A\cup B$ by using $v=u_k|_A$. Therefore loss of null acceptance relative to the count cut $m\le b$ in this block is at most
$$
 \sum_{s=0}^{D-1}\sum_{k>s}\frac{q^k}{Z_j}
    |u_k(b-s)-l_s(u_k|_A)|^2
 \le \frac{C}{\sqrt j}
 \sum_{s\ge0}\big[(q/q')^{s+1}+(s+1)^2q^{s+1}\big].
$$
Use $|x-y|^2\le2(|x|^2+|y|^2)$, the diagonal tail bound for the first term and the operator tail bound times the squared row norm for the second. Summing over spin probabilities, the loss is at most $C_r/\sqrt n$ plus the exponentially small discarded mass. For fixed $b$, the count test accepts with probability
$$
 1/2+(b+1/2)\sqrt{2/(\pi n)}+o(n^{-1/2})
$$
by symmetry and Stirling. So one sufficiently large constant $b$ gives acceptance at least one half for every sufficiently large $n$.

## Uniform false acceptance

The $B$ block of the graph projection is $L(I+L^*L)^{-1}L^*$. Thus the diagonal entry of $M_j$ at $m=b-s$ is bounded by $C_r(s+1)^2/\sqrt n$ in the strip. On $A$ use 1. For the combined effect, its compression to any count space is bounded by the same scalar times the identity, because within each multiplicity copy the count has dimension one.

For every cap alternative and $m\le b$ the probability of this count is at most $C h\,19^m/\sqrt n$ for large $n$. The binomial atom at this count decreases with the population of zero once it exceeds the empirical fraction, and the bound follows at $19/20$ from the central coefficient. For $S=\sigma^{\otimes n}$ use the triangle inequality on $\sqrt M\sqrt S$ after inserting the count projections:
$$
 \sqrt{\operatorname{Tr}(MS)}
 \le C_{r,b}\sqrt h\left[
 n^{-1/2}\sum_{s<D,\ s\ge0}(s+1)19^{-s/2}
 + n^{-1/4}\sum_{s\ge D}19^{-s/2}
 \right].
$$
The first sum is bounded and the second is $O(n^{-(\log 19)/2})$ with natural logs. Squaring proves the claim, with no diagonal assumption on the alternative. The argument does not identify the sharp constant or prove convergence of the normalized optimum.
