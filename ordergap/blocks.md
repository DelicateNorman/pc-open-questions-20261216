# Attaining the proposed asymptotic constant

We use the negative mixed coupling branch of Chai et al. [2], in the normalization of [1, Supplement]. References as in the [statement](statement.md). The model and its large-rank fixed points are prior work. Here we give a finite-rank parameterization and compute and optimize the **residual fraction** at first subleading order in rank.

## An exact family

Split $N=m+n$ into two positive integer block sizes. Within each block, use its coupling ($a$ or $b$) times $\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}$. On indices with two from each block use $g$ times the product of the within-block deltas. All other entries vanish. The fixed point equations for $g\ne0$ are [2, Eqs. (3.6)–(3.9)]
$$
 a=(m+8)a^2+ng^2,\quad b=(n+8)b^2+mg^2,\quad
 1=(m+2)a+(n+2)b+4g.
$$
Take $r=-g/b>0$, $u=a/b$, $\delta=u-r^2$, $b=1/(n+8+mr^2)$. The third equation becomes $m\delta=2(3+2r-u)$. Substituting this into the first equation gives $n\delta=2u(3u+2r-1)$. The steps reverse, so we need just
$$
 u=\frac{mr^2+6+4r}{m+2},\qquad
 n(u-r^2)=2u(3u+2r-1).
$$

Fix $1<r_0<3$ and set
$$
 y=\frac{3-r_0}{r_0^2(3r_0-1)},\quad x=\frac{y}{1+y},\qquad
 m=\lfloor xN\rfloor,\quad n=N-m.
$$
For large $N$ both ranks are positive. As a function of $r$ the left minus right side of the last equation divided by $2(1+r)$ converges locally uniformly near $r_0$ to
$$
 (3-r)/y-r^2(3r-1).
$$
Indeed $\delta=2(3-r)(1+r)/(m+2)$. The limiting function has a simple root at $r_0$ with negative derivative; signs on either side give actual roots $r_N\to r_0$. For these solutions $\delta>0$, $a,b>0$, so the two by two coupling matrix is positive definite. As a cross-check, $t=\lim Ng=-(3r_0^2-4r_0+3)/(2r_0)$ satisfies $4x(1-x)t^2(t-5)+3t+9=0$ from [2, Eq. (3.28)]. We used the unsquared equations for existence.

## Ordering and the subleading deficit

Write $B_1=(m+2)a+ng=-\beta$ and $B_2=(n+2)b+mg$. For a field with squared block lengths $y_i/12$,
$$
 24U=2(B_1 y_1+B_2 y_2)+a y_1^2+2g y_1 y_2+b y_2^2,\qquad y_i\ge0.
$$
We have $\beta\to3(r_0-1)/2>0$ by direct substitution. For $\beta>0$ the minimum is at $(\beta/a,0)$: the first derivative vanishes in the first coordinate and the remaining half derivative is
$$
 B_2+g\beta/a=6(a-g)>0
$$
by the fixed point identities (equivalently use $n\delta$). Convexity proves global optimality. Thus $Q=\beta^2/(a L)$. In the [residual identity](gap.md), $h=a$ along the minimizing direction, $D$ has eigenvalue $2\beta$ there, zero on the remaining first block, and $6(a-g)$ on the second block. In particular the following is exact:
$$
 \Delta=L(1-Q)=2\beta+6n(a-g).
$$

Use $nb\to1/(1+yr_0^2)$, $a/b\to r_0^2$ and $g/b\to-r_0$. Then
$$
 L/N\to\frac{9(r_0-1)^2}{2(3r_0^2-4r_0+3)},\qquad
 \Delta\to 9r_0^2-3 .
$$
Hence the limiting $N(1-Q)$ and its derivative as functions of $r=r_0$ are
$$
 f(r)=\frac{2(3r^2-1)(3r^2-4r+3)}{3(r-1)^2},\qquad
 f'(r)=\frac{4(3r^2-6r+1)(3r^2-2r+1)}{3(r-1)^3}.
$$
It diverges at $1$ and extends to $78$ at $3$, consistent with the separate fixed-$m=1$ calculation in [1]. The minimum is at
$$
 r_*=1+\sqrt6/3,\quad x_*=\frac{27}{50}-\frac{19\sqrt6}{100},\qquad
 f(r_*)=24+32\sqrt6/3.
$$

The symmetric matrix operator has eigenvalues $2a,2b$ on the respective traceless blocks and $2g$ on the mixed block. On the normalized two block identities its matrix has diagonal $((m+2)a,(n+2)b)$ and off-diagonal $\sqrt{mn}\,g$. This tends to a rank-one projector (trace one, determinant zero), while the other eigenvalues vanish. Hence this construction also establishes sharpness in the [one surviving eigenvalue theorem](one.md).
