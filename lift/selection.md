# Actual convergence to a fixed-point value

The argument in [upper.md](upper.md) can be sharpened. For **every** positive definite input we obtain
$$
 \lim_{n\to\infty}Z_n/Z_{n-1}=\lim_{n\to\infty} Z_n^{1/n}=b_\circ,
$$
where $b_\circ$ is **some** fixed-point Bethe value. The [open question](statement.md) is whether it must be the largest.

## Few possible stationary values

The Bethe quotient $b(m)=\prod_v Z_v/\prod_e Z_e$ is smooth on the open product of positive definite message cones in real coordinates. Its derivative vanishes at each BP fixed point. Indeed varying one incoming $m_{v,e}$ by $H$, the vertex derivative of $\log Z_v$ is
$$
 \operatorname{Tr}(C H)/\operatorname{Tr}(C m_{v,e}),
$$
where $C$ is the contraction against all other incoming messages. The message at the other end is proportional to $C^{\mathsf T}$, so the derivative of $\log Z_e$ is the same. These are the only terms.

The set of fixed-point values is compact by the bounds in [upper.md](upper.md). It has empty interior by Sard's theorem applied to $b$ on the open cones. In fact the set is finite: it is semialgebraic by real quantifier elimination, since the BP equations, positivity, normalization and the value can be specified by polynomial equalities and inequalities using real and imaginary parts. A semialgebraic subset of the line with empty interior is finite. The argument below only needs empty interior.

## Second deletion

Mark two distinct copies of each vertex, grouped into two layers. Contract with $B$ separately on each layer. Contracting the first with $B$ using (1) as in (2) reduces the unnormalized network to size $n-1$ with the second layer still marked; contract the latter in exactly the same manner. Equivalently, for $a_n=\prod_e(1+(D_e^2-1)/n)$ and $r_n=Z_{n-1}/Z_n$ one has
$$
 \operatorname{Tr}[(B\otimes B)R_{n,S}]=a_n a_{n-1}r_n r_{n-1}.
$$
Along any extracted subsequence as in (3), let $H$ be the inverse Bethe value of the random fixed point there. Then
$$
 r_n\to \mathbb E H,\qquad r_n r_{n-1}\to \mathbb E H^2 .
$$
All cluster values are bounded and bounded away from zero by (2)–(4) and compactness. Hence along every such subsequence,
$$
 r_{n-1}-r_n\to\operatorname{Var}(H)/\mathbb E H\ge0.
$$
In particular $(r_n-r_{n-1})_+\to0$. If $\liminf r_n<\limsup r_n$, choose $x$ strictly between them outside the possible inverse Bethe values. There are arbitrarily late upward crossings $r_{n-1}\le x<r_n$. Both terms along those crossings tend to $x$. Extracting (3) then forces $H=x$ almost surely, a contradiction. Thus $r_n$ converges and the same variance argument identifies its limit as an inverse Bethe value. Cesàro averaging the logarithms proves the $n$th-root assertion.
