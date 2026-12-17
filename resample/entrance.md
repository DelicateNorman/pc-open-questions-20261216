# A two-frequency entrance law

With the notation of [the product estimates](product.md) and [compactness](local.md), write
$$
 Z(t,p)=\int_0^\infty(e^{-px}-1+px)u(t,x)dx=p-A(t)+\int_0^\infty e^{-px}u(t,x)dx,\qquad p>0.
$$
For $v=p/N$ and $n=\lfloor Nt\rfloor$, $D_n(v)/N\to Z(t,p)/p^2$ locally uniformly in $t>0$. Indeed $N(H_n(v)-g_n)=pg_n+(1+v)N\sum_{k\ge1}w_n(k)((1+v)^{-k}-1)$. Thus the Riemann sums in the telescoped recursion (2) yield
$$
 \partial_t Z=AZ+\tfrac12(Z^2-p^2),\qquad 0< Z\le p .             \tag{8}
$$
The right side is continuous. We identify the boundary data as $t\downarrow0$ **after subtracting two frequencies**, avoiding a divergent second or third moment.

For $p,q>0$ put
$$
 K(p,q)=
 \begin{cases}
 c\displaystyle\int_0^\infty\left(\frac{e^{-px}-1+px}{p^2}
                     -\frac{e^{-qx}-1+qx}{q^2}\right)x^{-2-b}dx & b<2,\\
 c(q-p)/6 & b=2.
 \end{cases}
$$
Then
$$
 \frac{N^{b-1}}{L(N)}(D_0(p/N)-D_0(q/N))\to K(p,q).               \tag{9}
$$
For $b<2$, apply Riemann sums with $k/N=x$ using $N^{-2}B_k(p/N)\to(e^{-px}-1+px)/p^2$ for $k/N\to x>0$. By the integral formula for $B_k$ and its linear bound, the difference before division by $N^2$ is $O_{p,q}(\min(k^3/N,kN))$, giving integrable powers $x^{1-b}$ and $x^{-1-b}$ at the two ends. For $b=2$, the part $k>N$ contributes $O(1/N)$ before normalization. For $2\le k\le N$ the difference is
$$
 (q-p)k(k-1)(k+1)/(6N)+O_{p,q}(k^4/N^2)
$$
by Taylor expansion of the integral formula. The weighted errors sum to $O(1/N)$, while the weighted cubic has sum asymptotic to $c\log N$.

To propagate (9) we need a bound on $D_j(p/N)$ at early times. By running (2) backwards, for $0\le j\le N$ with $N$ an integer,
$$
 D_j(p/N)\le P_j\left(\frac{N}{pP_N}+\frac12\sum_{i=j}^{N-1}\frac1{P_{i+1}}\right).
$$
When $b>1$ this is $\le C_p(j+1)$ by (1) (sum in dyadic blocks, the ratio of logarithms grows at most linearly in the block index). For $b=1$ the bound is $C_p(j+1)(1+\log((N+1)/(j+1)))$, and for $b<1$ it is $C_p(j+1)^b N^{1-b}$. In all cases, with $\gamma=1$ if $b>1$, $1/2$ if $b=1$, and $b$ if $b<1$,
$$
 D_j(p/N)/N\le C_p((j+1)/N)^\gamma,\quad 2\gamma-b\ge0,\quad Z(t,p)=O_p(t^\gamma)\quad(t\downarrow0).
$$
Taking the difference of (2) at $p/N,q/N$, dividing by $P_{j+1}$ and telescoping cancels the $\zeta_j^2$ term exactly. For $0<t<1$ the accumulated error in the scaled difference (9) up to $n=\lfloor Nt\rfloor$ is at most
$$
 C_{p,q}\frac{N^{b-1}}{L(N)}
 \sum_{j<n}\frac{((j+1)/N)^{2\gamma}}{P_{j+1}}
 \le \frac{C'_{p,q}}N\sum_{j<n}((j+1)/N)^{2\gamma-b}
 \le C''_{p,q} t^{1+2\gamma-b}.
$$
Taking first the subsequential limit and then $t\downarrow0$ gives
$$
 \lim_{t\downarrow0}Y(t)\left(\frac{Z(t,p)}{p^2}-\frac{Z(t,q)}{q^2}\right)=K(p,q).                 \tag{10}
$$
