# Local control without a finite cubic moment

Continue with [the binary setting](product.md). The block and two-speed arguments below adapt the ideas in Lemmas 2.5 and 3.2 of [Hexagon 2612.02330v2](https://hexagonmath.org/pdf/2612.02330v2). Their hypotheses on moments do not hold here. We supply a far-field induction instead of using a cubic-moment bound.

In this note use $w_j$ on the positive integers only, with zero extension, and put $W_j=\sum_{k\ge1}w_j(k)\le2(g_j-1)\le C/(j+1)$. For $k\ge1$,
$$
 w_{j+1}(k)=\zeta_j w_j(k+1)+\tfrac12(w_j*w_j)(k+1).              \tag{4}
$$
We claim for $n\ge0,\ k\ge1,\ d=n+k$,
$$
 w_n(k)\le M e^{A n/d} P_n L(d)d^{-2-b}.                         \tag{5}
$$
Constants $A,M$ are chosen in this order.

First for $0\le r<n$ set $a_j(i)=w_j(i-j+r)$ for $r\le j\le n$. Then $a_{j+1}(i)\le a_j(i)+\tfrac12(a_j*a_j)(i+j-r)$ also when the output index is outside the positive range. The envelope $U(i)=\max_{r\le j\le n}a_j(i)$ thus has $\ell^1$ norm at most $W_r+\tfrac12\sum_{j\ge r}W_j^2\le C/(r+1)$. Since the arguments $i+j-r$ are distinct, at $i=k+n-r$,
$$
 w_n(k)\le w_r(d-r)+\tfrac12\|U*U\|_1\le w_r(d-r)+ C/(r+1)^2.    \tag{6}
$$

Induct on $n$, starting from the assumed tail. Suppose $n/d\le 1/A$, where $A\ge2$, and write $j=n-1$. In the convolution in (4) use the inductive bound on the larger index $k+1-i$ and sum over $1\le i\le(k+1)/2$, dropping the factor $1/2$ even at the diagonal. The bound for that factor divided by $M e^{A j/d} P_j L(d)d^{-2-b}$ is at most
$$
 (1-i/d)^{-2-b}\exp[(A j/d)i/(d-i)]\le 1+C_0 i/d
$$
by bounded derivative on $[0,1/2]$ with exponent $2+b\le4$ and $A j/d\le1$. Thus (4), divided by the same reference, is bounded by $\zeta_j+W_j+C_0g_j/d=g_j(1+C_0/d)$. Taking $A\ge C_0$ proves (5) in this region.

If $n/d>1/A$, use (6) with $r=\lfloor\epsilon n\rfloor$. For large $n$,
$$
 P_r/P_n\le C((r+1)/(n+1))^{b/2}
$$
by (1) and $L(n+1)/L(r+1)\le C_b((n+1)/(r+1))^{b/2}$. Choose $\epsilon$ small enough to make the ratio at most $1/2$ for large $n$. Then $w_r(d-r)$ contributes at most half the target bound by induction, and $P_n L(d)d^{-2-b}\ge c_A n^{-2}$ since $n<d<An$. Taking $M$ large absorbs the remainder, as well as the finitely many small $n$ with $d<An$. This closes the induction. In particular, for $a=b/2$,
$$
 w_n(k)\le C\frac{(n+1)^a}{(n+k)^{2+a}} .                        \tag{7}
$$

## Continuity under scaling

Let $T$ denote the left shift on positive indices. With $V_j=w_j*w_j$, (4) reads $w_{j+1}=Tw_j+\tfrac12 TV_j+e_j$, with $\|e_j\|_\infty\le C(j+1)^{-4}$ since $1-\zeta_j=\sum2^{-k}w_j(k)=O((j+1)^{-2})$. In particular $\|w_{j+1}-Tw_j\|_\infty\le C(j+1)^{-3}$. Also
$$
 V_{j+1}(k)=V_j(k+2)+Q_j(k),\qquad
 \|Q_j\|_\infty\le C(j+1)^{-4}.
$$
Indeed replacing $w_{j+1}$ by $Tw_j$ in either convolution factor costs at most the supremum error times $O((j+1)^{-1})$, and $(Tw_j)^{*2}(k)=V_j(k+2)-2w_j(1)w_j(k+1)$ for $k\ge1$.

Iterating the $w$ relation from $r$ to $n$ leaves $w_r(n+k-r)+\tfrac12\sum_{j=r}^{n-1}V_j(n+k-j)$ up to $O((r+1)^{-3})$. The forward difference in $k$ of this sum without its prefactor equals
$$
 V_n(k)-V_r(n+k-r)-\sum_{j=r}^{n-1}Q_j(n+k-j-1),
$$
bounded by $C(r+1)^{-3}$. By (7), for $h\ge0$ an integer,
$$
 |w_n(k+h)-w_n(k)|\le C\left(\frac{(r+1)^a}{(n+k)^{2+a}}+
                           \frac{h+1}{(r+1)^3}\right).
$$
For $h<n$ take $r=\lfloor n((h+1)/n)^{1/(3+a)}\rfloor$ (allow $r=n$). For $h\ge n$ use (7). This gives a uniform modulus $C((h+1)/n)^{a/(3+a)}$ after multiplication by $n^2$. Iterating the one-step shift error gives the same time modulus plus $Ch/n$.

Hence along a subsequence of any $N\to\infty$,
$$
 N^2 w_{\lfloor Nt\rfloor}(1+\lfloor Nx\rfloor)\to u(t,x), \qquad
 Y_N(t):=\frac{N^b}{L(N)P_{\lfloor Nt\rfloor}}\to Y(t)\asymp t^{-b}
$$
locally uniformly on $t>0,\ x\ge0$. Use Arzelà–Ascoli on linear interpolants and the moduli above; the product convergence along a further subsequence follows from (1) and the increments of $\log P_n$. The bound $u(t,x)\le Ct^a/(t+x)^{2+a}$ allows passage to mass and first moments by Riemann sums, uniformly on compact time intervals. Therefore $\int xu(t,x)dx=1$, and $N(g_{\lfloor Nt\rfloor}-1)\to A(t):=\int u(t,x)dx$ because $1-\zeta_n=O((n+1)^{-2})$. Consequently $Y'=-AY$.
