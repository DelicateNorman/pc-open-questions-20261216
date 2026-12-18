# Bare path comparison: normalized characteristic polynomials

Supplement to the [cell problem](statement.md). Here the cell is just an $N$-edge path without any side routes. We give a stronger benchmark in this subclass for review, not needed to check the threshold interval. Start with [the passage identity](passage.md); see also [all integer orders](orders.md).

Sources: Wampler and Barato [arXiv 2110.14540v1](https://arxiv.org/pdf/2110.14540v1) (6),(7),(19)–(22), Samuil Petkov [Hexagon 2611.00566v1](https://hexagonmath.org/pdf/2611.00566v1) Theorem 1 and Proposition 11, and [public preregistration 35280](https://github.com/the-omega-institute/trureturing/issues/35280) for the four-state skewness proof strategy. The latter used signed perturbations keeping the quadratic coefficient fixed and addressed N=4 only. We instead vary a single critical value at first order and compute its acceleration in the normalized coefficients. The intended **lower** bounds in the prose and Figures 1–4 of Wampler–Barato are distinct from the reversed inequality signs printed in their arXiv v1 Eqs. (20)–(21). For instance at $A=\log 4$ the homogeneous two-phase path has $S^2/A=338/27$, larger than the one-phase $1452/125$ by (19). We use the log affinity, consistent with their rates in §4.2.

Let $A>0$, $k=\tanh(A/4)$, $c=\coth(A/2)=(k+1/k)/2$. Write $F=x+p x^2+r x^3+g x^4+\cdots$ for the normalized polynomial of degree at most $N$ with $F(0)=0,F'(0)=1$. Require $F+k,F+1/k$ to have only real negative roots. In Petkov's notation $F(x)=P(Dx/a_1)/D$ with $D=U-V_{\rm rates}>0$. Zeros of higher coefficients allow degree drops.

Let $\phi(x)=\int_0^{F(x)}(1+2ct+t^2)^{-1/2}\,dt$ and $W(z)=-\phi(-z)$. Then $W$ is the logarithm of the one-period passage MGF after normalizing the mean to one. In particular
$$
 V=W''(0)=c-2p,\quad T=W'''(0)=3c^2-1-6cp+6r,
$$
$$
 K=W''''(0)=15c^3-9c-12(3c^2-1)p+12cp^2+24cr-24g.
$$
The scaled objectives after dividing out $\sqrt A$ and $A$ respectively are $T/V^{3/2}$ and $K/V^2$.

## Compact relaxation and critical points

For a shift $t\in\{k,1/k\}$, factor $F(x)+t=t\prod_{i=1}^N(1+v_ix/t)$ with $v_i\ge0$ and $\sum_i v_i=1$. Each translated-root condition defines a compact set; take their intersection. In particular $p\le k/2$ and $V\ge c-k>0$. Also $T\ge2V^2$: with the larger shift and $H_j=\sum_i v_i^j$,
$$
 T-2V^2=c^2-1+(ck-k^2)(1-H_2)+2k^2(H_3-H_2^2).
$$

In degree $m\ge2$, write $F'=\prod_{i=1}^{m-1}(1+y_i x)$ with $y_1>\cdots>y_{m-1}>0$. Indeed the derivative interlaces each translate, and a repeated derivative root would have to be a root of both. The critical values $F(-1/y_i)$ are at most $-1/k$ for odd $i$ and at least $-k$ for even $i$. These inequalities suffice locally, since each monotonicity interval crosses both levels, counting shared endpoints twice. The tail at $-\infty$ has sign $(-1)^m$ and $F(0)=0$.

In the coefficients of degrees 2 to $m$, the critical values are smooth local coordinates: the Jacobian is evaluation of $x^2,\ldots,x^m$ at distinct nonzero critical points. Vary only value $j$ while fixing all others. Use $p$ itself as a parameter, since the tangent with quadratic coefficient one is
$$
 \dot F(x)=x^2\prod_{i\ne j}(1+y_i x)=x^2 F'(x)/(1+y_j x).
$$
The sign of its evaluation at the moving point is $(-1)^{j-1}$. For a tight constraint the allowed change has $dp<0$; for a slack one both signs are allowed. With $y=y_j$,
$$
 \dot r=2p-y,\qquad \dot g=3r-2py+y^2,\qquad
 \dot y=2+\sum_{i\ne j}y_i/(y_i-y).
$$
The last formula follows by differentiating $F'(-1/y)=0$.

## No slack minimum for either objective

The derivatives of the two objectives are $3V^{-5/2}A_j$ and $4V^{-3}B_j$ with
$$
 A_j=T-2V(V+y),\qquad B_j=K-3VT-6Vy(V+y).
$$
Indeed $\dot V=-2$, $\dot T=-6(V+y)$, $\dot K=-12T-24y(V+y)$. Both signs are controlled by expressions strictly decreasing in $y$. A local minimum in this degree requires the applicable expression to be nonpositive at each index and zero at slack indices. Therefore only the last index can be slack. There $\dot y\ge2$ and
$$
 \dot A_j=2(V-y-V\dot y)<0,
$$
$$
 \dot B_j=-6[T-3V^2-3Vy+2y^2+V(V+2y)\dot y]<0
$$
by $T\ge2V^2$. A stationary point with this slack is therefore a strict maximum along its own coordinate. Every minimum is fully tight.

With every critical value tight the affine vertical normalization $H=(2F+k+1/k)/(1/k-k)$ has alternants $-1,+1,\ldots$. Thus $H$ is a Chebyshev polynomial up to affine argument: between the two outermost solutions of $H^2=1$, the interior derivative roots are double zeros of $H^2-1$ and the endpoints simple. Comparing leading coefficients gives $(H^2-1)m^2=(x-a)(x-b)H'^2$. The last interval has $H(b)=1$; map $[a,b]$ increasingly to $[-1,1]$ to get $T_m$ by the Chebyshev equation. Since $H(0)=\cosh(A/2)$ and $H'(0)=2/(1/k-k)$, the argument at zero is $\cosh(A/(2m))$ and the horizontal scale is fixed. This is the homogeneous ring polynomial, including degree one. Consequently the only candidates for the lower envelopes are the uniform $m$-rings $1\le m\le N$. See the [fast-block construction](passage.md) for sharpness at fixed $N$.
