# Bounds on the normalized high moments

For [the question and sources](statement.md), take $J_d=e^{-\xi d}$ with $\xi>0$ fixed (the question uses $\xi=\log 2$). The interaction is $J_{|i-j|}V_{ij}$ where $V_{ij}=P_i X_j+X_i P_j$ and $P=|1\rangle\langle1|$. Write $H_S$ for the sum on a finite set $S$, $C_N=\operatorname{ad}_H^N(X_0)$ for the infinite-volume limit at **fixed** $N$, and $\Omega$ for the all-zero product vector. Use normalized trace for the 2-norm, operator norm for $\|\cdot\|$, and vector norm on states. Put
$$
 E=\lim_{b\to\infty}\frac{\|H_{[1,b]}\|}{b},\qquad
 R_N(F)=\xi L(N)\left(\frac{F}{N!}\right)^{1/N}.
$$
Here $L$ is the [tower count](trees.md). Our claims for review are:
$$
 \lim_N R_N(\|C_N\Omega\|)=E,\qquad
 E\le\liminf_N R_N(\|C_N\|_2)
 \le\limsup_N R_N(\|C_N\|_2)\le 2E,
 \qquad
 \lim_N\left(\frac{\|C_N\|_2}{\|C_N\|}\right)^{1/N}=1 .
$$
The last assertion allows either operator or normalized trace norms in the *open* prefactor problem. It does not replace either of them by the vacuum norm.

## Energy density

Set $e_b=\|H_{[1,b]}\|/b$. Each $V$ has norm $\sqrt2$ and nonnegative entries. The largest eigenvalue is the norm and has a nonnegative unit eigenvector. Dropping terms only decreases this norm by entrywise comparison, so $b e_b$ is superadditive. It is bounded above by $b\sqrt2\sum_{d\ge1}J_d$ and $e_2>0$. Thus $E=\sup e_b$ exists. Cutting a long interval into blocks of length $b$ costs at most $\sqrt2\sum dJ_d$ per cut by triangle inequality, since at most $d$ pairs at distance $d$ straddle a cut. Taking lengths that are multiples of $b$ proves
$$
 e_b\le E\le e_b+\frac{\sqrt2}{b}\sum_{d\ge1}dJ_d .
$$
In particular $E$ is computable with certified error for the dyadic weights $J_d=2^{-d}$. Compressing the gaps in any set of $b$ sites to a contiguous interval increases the entries after relabeling. Hence $\|H_S\|\le E|S|$.

## Separating the growing steps

Expand in finite volume containing site 0. Track the set of sites seen so far, initially just 0. A pair disjoint from it contributes zero. An internal step uses a pair already inside; summing all internal choices at that step gives exactly $\operatorname{ad}_{H_S}$. A growth step adds one site by an edge from a known site, with commutator norm cost at most $2\sqrt2 J_d$. Keep the same seen set even if the actual support shrinks. Thus the $k$ growth steps form an embedded tree rooted at 0, in parent-first order. This groups terms before taking the norm of each internal operation.

Use $a=2E$ for the operator bound. For the vacuum, $H\Omega=0$ in every volume so that $C_N\Omega=H^N X_0\Omega$ there. One may instead expand the latter product: disjoint terms kill the exterior vacuum, and summing internal choices gives multiplication by $H_S$ with cost at most $E|S|$. Thus here use $a=E$; the same upper bound on growth costs still works.

Define for $\eta>0$
$$
 S_k(\eta)=(2\sqrt2)^k\sum_{\mathcal T}\exp[-\eta D(\mathcal T)-J(\mathcal T)],\qquad S_0=1,
$$
with $D$ the total length and $J$ the log hook cost in [trees.md](trees.md); the sum is over actual trees on $k+1$ sites of the infinite line rooted at zero, not growth orders. There are $\binom Nk$ choices of growth times and $k!\exp(-J)$ allowable orders for each tree. Consequently after division by $N!$ the total bound from $k$ growth steps is
$$
 S_k(\xi)\frac{(a(k+1))^{N-k}}{(N-k)!}. \tag{1}
$$
This estimate holds also for partial sums specified by the growth tree and growth times, provided all internal choices are summed.

There are at most $4^k$ rooted ordered tree shapes (encode the depth-first contour by $2k$ bits). Summing independent signed edge displacements, allowing collisions for an upper estimate, gives $\sum_{\mathcal T}e^{-\delta D}\le(8\sum_{d\ge1}e^{-\delta d})^k$ for every $\delta>0$. This counts every distinct embedding since its children can be ordered by position. Apply the tree lower bound with $\eta-\delta>0$ to the remaining cost and then let $\delta\downarrow0$. This gives
$$
 S_k(\eta)\le \exp[-(\eta-o(1)) k L(k)] . \tag{2}
$$
The fixed-order infinite-volume limit exists: the growth tree sum is absolutely dominated, and once all its vertices are present the internal sums and growth operations are unchanged. This defines $C_N$ in operator norm (embed by tensoring with identities), hence also its trace norm of order two and its action on the vacuum. Equivalently, the latter is the norm limit on the Hilbert space based on finite excitations.

## Optimizing the upper bound

Let $l=L(N)$ and fix $0<\epsilon<1$. Set $t=(1-\epsilon)\eta l/a$. For either $a$, replacing $\xi$ by $\eta$ in the numerical majorant, the sum in (1) is at most
$$
 t^{-N}\sum_{k\le N} S_k(\eta)t^k e^{a(k+1)t}.
$$
For $k\le\sqrt N$ the sum without $t^{-N}$ is $\exp(o(N))$ by the exponential-in-$k$ displacement bound and $l=O(\log N)$. For $k>\sqrt N$ we have $L(k)\ge l-1$ eventually, since $\sqrt{T_{l-1}}\ge T_{l-2}$. By (2), each summand without $t^{-N}$ is then at most $\exp[-(\epsilon\eta/2) k l]$ for sufficiently large $N$. Use $\eta=\xi$ and send $\epsilon$ to zero to get limsup at most $a$.

## Lower bound from a fixed block

Put $k=\lfloor N/(\xi l)\rfloor$. Only in this paragraph take products on the vacuum in finite volume containing $[0,k]$. Every entry of every bond is nonnegative. During the first $k$ steps keep only histories growing the [constructed tree](trees.md) on that interval. They end at the vector with all $k+1$ bits there equal to one and have total amplitude at least
$$
 k!\exp[-\xi k l-O(k)].
$$
Indeed each oriented growth activates a zero next to an occupied parent with amplitude $J_d$, including long jumps; apply the hook formula and $L(k)\le l$.

Fix $b\ge2$. For the remaining $N-k$ steps retain only interactions inside $q=\lfloor(k+1)/b\rfloor$ disjoint consecutive blocks of size $b$ in the interval. Their sum has a unit eigenvector given by the product of nonnegative top eigenvectors with eigenvalue $qb e_b$ (leave unused sites in their current state). The single-block overlap $u_b$ with the all-ones vector is strictly positive: the vacuum is isolated and the graph on nonempty bit sets is connected, since one can add every missing bit from any occupied site, and all bonds are present. Projecting the retained evolution on this product gives the bound
$$
 \|C_N\Omega\|\ \ge\ k!e^{-\xi k l-O(k)} u_b^q (qb e_b)^{N-k},
$$
which passes to infinite volume. This use of a fixed block avoids assuming a uniform overlap estimate as $b$ grows. By Stirling, $\log(k!)=k\log k-k+o(N)$, $qb/k\to1$, $k=o(N)$ and $\xi k l=N+o(N)$. Hence
$$
 \frac1N\log\left(\frac{\|C_N\Omega\|}{N!}\right)
 \ge \log\left(\frac{e_b}{\xi l}\right)+o(1).
$$
Take $N\to\infty$ first, then $b\to\infty$. This proves the vacuum limit and gives the operator lower bound.

## Normalized trace versus operator norm

A single matrix element in an arbitrarily large volume does not directly give a useful normalized trace bound. Instead truncate the grouped expansion of $C_N/N!$ to $k\le N/\sqrt l$ and $D\le Nl$. Call the result $B_N$. The omitted operator norm has $N$-th root $o(1/l)$:

* For larger $k$ the upper-bound computation with $\epsilon=1/2,\eta=\xi,a=2E$ gains an extra factor bounded by $N e^{-cN\sqrt l}$ outside $t^{-N}$.
* For larger $D$, keep a factor at most $\exp(-\xi Nl/2)$ and use the sum with $\eta=\xi/2$. Its $N$-th root before this additional saving is $O(1/l)$.

All retained histories are on at most $1+N/\sqrt l$ sites in $[-Nl,Nl]$. In the Pauli basis this means at most
$$
 \sum_{j\le1+N/\sqrt l} \binom{2Nl+1}j3^j=\exp(o(N))
$$
possible strings by $\binom mj\le(em/j)^j$. They are orthonormal for normalized trace and each has norm one. Thus $\|B_N\|\le e^{o(N)}\|B_N\|_2$ by Cauchy–Schwarz. By the vacuum lower bound, the removed error is negligible even compared with $e^{-o(N)}\|C_N\|/N!$. Using $\|\cdot\|_2\le\|\cdot\|$ on that error proves the ratio assertion.
