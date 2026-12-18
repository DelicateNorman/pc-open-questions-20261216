# Why bounded width fails for the word metric

This concerns the [sequential group model](statement.md) at fixed $n$, not the coordinate of a tagged polymer. Write $\mathbb P_m,\mathbb E_m$ for conditioning a walk of length $2m$ to close. Define $D_k=|X_k|$ for the length of the prefix product in this bridge. Use $d=\lceil n/2\rceil$.

We submit for review, for all sufficiently large $m$ and integer $r\ge0$,
$$
 \sup_{m/2\le k\le3m/2}\mathbb P_m(D_k\le r)
 \le C(r+2)^{3d}\frac{\log m}{m}.
$$
The constants here and in the [upper bounds](maximum.md) may depend on the fixed positive step weights and $n$.

## Return estimates

Write $p$ for the symmetric one-step probability, $p_j=p^{*j}$, $P=\lambda(p)$ for convolution on $\ell^2(G)$ and $\rho=\|P\|$. We have $0<\rho<1$. Indeed generators 1 and 2 generate a free group by the reduced traces in [the ball estimate](traces.md). Split off a positive multiple of the uniform walk on these two generators and their inverses. It acts separately on four-regular trees (cosets), with norm at most $\sqrt3/2$: orient away from a root and bound twice the product of absolute values at parent and child by the parent's square divided by $\sqrt3$ plus $\sqrt3$ times the child's square. Sum over edges and divide by four. The remainder after normalizing its mass is a contraction.

Set
$$
 a_j=\rho^{-2j}p_{2j}(e)=\|(P/\rho)^j\delta_e\|_2^2,\qquad b_j=-\log a_j .
$$
The $a_j$ are moments of a probability on $[0,1]$ (the spectral measure of $(P/\rho)^2$ at $\delta_e$), hence nonincreasing and log-convex. In particular $b_j$ is nondecreasing and concave. Since $P$ is self-adjoint, applying the ball estimate to $p_j$ gives
$$
 \rho^j=\|P^j\|\le(j+1)^{3d/2}\sqrt{p_{2j}(e)},\quad
 0\le b_j\le 3d\log(j+1).
$$

We need $a_j\le C/(j+1)$. Here is an elementary proof of the requisite summability; compare Tang, Introduction, for the simple walk fact. For $0<t<1/\rho$ let $G_t(x,y)$ be the Green series weighted by $t$ per step. It is symmetric, with constant diagonal $Z=G_t(e,e)$. For a neighboring generator $s$, $h_s=G_t(e,s)/Z$ is the weighted first-hit sum from $e$ to $s$ by splitting off visits after the first, and similarly in reverse. Thus the weight of loops at $e$ avoiding $s$ equals $Z(1-h_s^2)$.

Adding the steps from $s$ to $e$ and back at the two ends makes these loops first returns to $s$. The first return sum is $1-1/Z$ by renewal, so $t^2 p(s)^2 Z(1-h_s^2)\le1$. If $Z$ diverged at $1/\rho$, all $h_s$ would tend to one. But by taking the first step from $e$,
$$
 \sum_s p(s)h_s=(1-1/Z)/t,
$$
which would tend to $\rho<1$. Thus $\sum a_j<\infty$ by monotone convergence, giving the desired bound by monotonicity.

## Central cuts

By Cauchy–Schwarz and [rapid decay](traces.md),
$$
 \|1_{B_r}p_{2j}\|_2
 =\sup_{q\ge0,\,\operatorname{supp}q\subset B_r,\,\|q\|_2=1}
 \langle p_j,\lambda(q)p_j\rangle
 \le (r+1)^{3d/2}\rho^{2j}a_j.
$$
Here $B_r$ is the ball at the identity, and the equality uses symmetry of $p_j$. For $p_{2j+1}$ the corresponding norm is at most $\|1_{B_{r+1}}p_{2j}\|_2$, by propagation by one step and contraction.

The exact conditional mass at $x$ is $p_k(x)p_{2m-k}(x)/p_{2m}(e)$. By time reversal suppose $m/2\le k\le m$ and put $i=\lfloor k/2\rfloor$. Cauchy–Schwarz on the ball gives
$$
 \mathbb P_m(D_k\le r)\le C (r+2)^{3d}\frac{a_i a_{m-i}}{a_m}.
$$
Indeed for odd $k$, we initially get $\rho^{-2}a_i a_{m-i-1}/a_m$, and $a_{j+1}\ge a_j a_1$ by log-convexity.

Take $h=\lfloor m/\log m\rfloor\le i$ for sufficiently large $m$. As $i\le m-i$, concavity gives
$$
 b_i-b_h\ge (1-h/i)(b_m-b_{m-i}),\qquad
 b_i+b_{m-i}-b_m\ge b_h-(h/i)b_m\ge b_h-C .
$$
The ratio is therefore at most $C a_h\le C'\log(m)/m$. This proves the central-cut bound.

## Implication for the entire loop

The conditioned step law is invariant under cyclic shifts: a cyclic permutation conjugates the total product and preserves the probability of the word. Thus for length $L=2m$ and squared gyration $R_m^2$ as defined in [the question](statement.md),
$$
 \mathbb E_m R_m^2=\frac1{2L}\sum_{k=0}^{L-1}\mathbb E_m D_k^2.
$$
Choosing $r=\lfloor c(m/\log m)^{1/(3d)}\rfloor$ with $c>0$ small makes the probability at most $1/2$ on the middle half of the cuts. In particular for a new positive constant,
$$
 \mathbb E_m R_m^2\ge c'(m/\log m)^{2/(3d)}.
$$
This rules out bounded mean-square gyration at every fixed width in the question. It says nothing directly about the spatial span of one thread.
