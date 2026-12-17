# A difference propagated through the binary critical recursion

Result for independent review. Fix a nonnegative integer law with
$$
 w_0(k)=2^k\Pr(X_0=k)\sim c k^{-2-b},\qquad 0<b\le2,\quad c>0,\qquad
 \mathbb E[(X_0-1)2^{X_0}]=0 .
$$
Take $X_{n+1}=(X_n^{(1)}+X_n^{(2)}-1)^+$ in distribution with independent copies. Write $w_n(k)=2^k\Pr(X_n=k)$ including $k=0$, $\zeta_n=w_n(0)$, $g_n=\sum w_n(k)$ and $P_n=\prod_{i<n}g_i$. Let $L(x)=1$ for $b<2$ and $L(x)=\log(e+x)$ for $b=2$. We will show
$$
 P_n\asymp(n+1)^b/L(n+1),\qquad g_n-1\asymp1/(n+1).                 \tag{1}
$$
For $b<2$ the product bound is due to Chen–Shi (2021), Theorem 1.1. Here is an argument covering the endpoint as well.

With $G_n(z)=\mathbb E z^{X_n}$ define $H_n(v)=(1+v)G_n(2/(1+v))$. From $zG_{n+1}(z)=G_n(z)^2+(z-1)\zeta_n^2$,
$$
 H_{n+1}(v)=\tfrac12(H_n(v)^2+(1-v^2)\zeta_n^2).
$$
The first tilted moment stays finite by independence, and $H_n'(0+)=0$ propagates. Thus $\sum k w_n(k)=g_n$, so $\sum_{k\ge2}(k-1)w_n(k)=\zeta_n$ and $1\le g_n\le2$ (use $w_n(1)\le2(1-\zeta_n)$). For $v>0$ write
$$
 D_n(v)=(H_n(v)-g_n)/v^2=\sum_{k\ge2}w_n(k)B_k(v),
 \qquad B_k(v)=\frac{(1+v)^{1-k}-1+(k-1)v}{v^2}
 =k(k-1)\int_0^1(1-r)(1+vr)^{-k-1}dr .
$$
These functions are decreasing. Also $v B_k(v)$ is increasing by convexity of the numerator and is bounded by $k-1$. Hence $v D_n(v)\le\zeta_n\le1$. In particular
$$
 D_{n+1}(v)=g_nD_n(v)+\tfrac12(v^2D_n(v)^2-\zeta_n^2).             \tag{2}
$$

For $0<v\le1$, uniformly for $k\ge2$,
$$
 B_k(v)-B_k(2v)\asymp\min(v k^3,k/v),\qquad B_k(v)\le\min(k^2,k/v).
$$
For $kv\le1$ the integral formula and the mean value theorem suffice, restricting to $1/4\le r\le1/2$ for the lower bound. For $kv\ge1$, the upper bound follows from $vB_k(v)\le k$. For the lower bound restrict to $1/(4kv)\le r\le1/(2kv)$, where the difference of the two powers is at least $(k+1)vr(1+2vr)^{-k-2}\ge e^{-2}/4$.

Put $E_n(v)=D_n(v)-D_n(2v)$. By Cauchy–Schwarz and $\sum k w_n(k)\le2$,
$$
 D_n(v)^2\le2\sum_{k\ge2}w_n(k) B_k(v)^2/k\le C E_n(v)/v .
$$
Then (2) and monotonicity of $v D_n(v)$ give
$$
 (g_n-Cv)E_n(v)\le E_{n+1}(v)\le g_n E_n(v).
$$
Summing the kernel comparison with the given initial tail yields $E_0(v)\asymp v^{b-1}L(1/v)$ as $v\downarrow0$ (split at $1/v$). Take $v=\epsilon/n$ for fixed small $\epsilon>0$. The lower recursion gives $E_n(v)\ge(1-Cv)^n P_n E_0(v)$, whereas $E_n(v)\le1/v$. This proves the upper product bound.

The upper recursion gives for all $R\ge2$
$$
 \sum_{k\ge R} k w_j(k)\le C E_j(1/R)/R\le C P_j L(R)/R^b.        \tag{3}
$$
Choose $\delta>0$ small. If $P_n<\eta n^b/L(n)$ with $\eta$ sufficiently small depending on $\delta$, then (3) for $R=\delta n$ and $j\le n$ gives $\sum_{1\le k<R}k w_j(k)\ge1/2$ for all sufficiently large $n$. As $g_j-1=\sum_{k\ge1}(1-2^{-k})w_j(k)$, this forces $g_j-1\ge 1/(4\delta n)$. Thus $P_n/P_{\lfloor n/2\rfloor}\ge\exp(1/(16\delta))$ for large $n$. Choose $\delta$ such that this exceeds 16. Since $n^b/L(n)$ increases by a factor at most 9 from $\lfloor n/2\rfloor$ to $n\ge2$, induction with a reduced initial constant proves the lower product bound.

Using the upper product estimate in (3) with $R=K(n+1)$ and a sufficiently large fixed $K$ gives $g_n-1\ge c'/(n+1)$ by the same argument. Finally $u_n=g_n-1>0$ satisfies $u_{n+1}\le u_n+u_n^2/2$ by the formula for $H_{n+1}(0)$. Hence $u_{n-j}\ge (1/u_n+j/2)^{-1}$. For $1\le j\le\lfloor n/2\rfloor$, summing these lower bounds gives at least a constant times $\log(1+n u_n)$ up to a bounded additive error, whereas $\sum u_{n-j}\le2\log(P_n/P_{\lfloor n/2\rfloor})=O(1)$. This gives (1).
