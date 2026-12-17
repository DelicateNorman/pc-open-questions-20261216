# Uniform rapidity and transfer bounds, and the phase convention

Use the notation of [Kaneko, Motegi and Sato (KMS)](https://arxiv.org/pdf/2611.25343v1) in healing-length units: circumference $\Lambda>0$, coupling $c=\Lambda/N$, time $\tau$, and $q=2\pi/\Lambda$. Thus $c\bar n=1$. Let $x^{(p)}$ be the ordered real solutions of
$$
\Lambda x_j+\sum_l\theta(x_j-x_l)=2\pi I_j^{(p)},\qquad
\theta(v)=2\arctan(v/c),\quad
I_j^{(p)}=j-(N+1)/2+1_{\{j>N-p\}} .
$$
Take $1\le j\le N$, $0\le p<N$, $N\ge2$. Existence and uniqueness also follow directly: integrate the equations to get the gradient of the sum of $\Lambda\|x\|^2/2$, the pair primitives of $\theta$ from zero, and the negative linear term. Its Hessian is at least $\Lambda I$, it is coercive, and the left side at the solution has the same ordering as the coordinates because the common counting function is increasing. Summing gives $\sum_j x_j=qp$.

**Bound.** Uniformly in $N,p$ the roots lie in $[-3,q+3]$. If $E_p=\sum_j (x_j^{(p)})^2$, then for $0\le p<p+m<N$,
$$
\left|\frac{E_{p+m}-E_p}{qm}\right|\le 2(q+3).
$$
No assumption about the ordering of energies in different momentum sectors is required.

To prove the root bound write, by the complementary arctangent identity,
$$
\Lambda x_j=2\pi 1_{\{j>N-p\}}+2\sum_{l\ne j}\arctan(c/(x_j-x_l)).
$$
Set $h_j=(x_j-q)_+$ and $M_a=N^{-1}\sum_j h_j^a$ with $M_0=1$. Multiply by $h_j^r$, $r\ge1$ integer, and sum. Combining the two orientations of each pair, using $\arctan z\le z$ for $z>0$ and the monotone 1-Lipschitz truncation, gives
$$
\Lambda\sum_j h_j^{r+1}\le
2c\sum_{j>l}\sum_{a=0}^{r-1} h_j^a h_l^{r-1-a}.
$$
The inner sum is symmetric. Including the missing diagonal on the right only increases the double sum, whence $M_{r+1}\le\sum_{a=0}^{r-1}M_a M_{r-1-a}$. In particular $M_1\le\sqrt{M_2}\le1$. This recursion is bounded term by term by the Motzkin numbers: nonnegative walks from 0 back to 0 of length $k$ with steps $-1,0,1$. Indeed the empty walk and the length-one walk give the two initial values; splitting after an initial horizontal step, or at the first return after a rise, adds a nonnegative term to our recursion. There are at most $3^k$ walks. Thus for each fixed $N$, $\max_j h_j\le 3N^{1/k}$ for every $k\ge2$, proving the bound. Apply the same argument to $-x$ with cutoff zero and nonpositive driving terms to obtain the lower bound.

For two labels put $x=x^{(p)}$, $y=x^{(p+m)}$. At the minimum of $y_j-x_j$ the difference of the phase sums is nonpositive, strictly negative unless the displacements are constant. The right side of the subtracted equations is nonnegative, and summation gives $\sum_j(y_j-x_j)=qm>0$. Thus every displacement is positive. The energy estimate follows by summing $(y_j-x_j)(y_j+x_j)$.

**Adjacency.** For $m=1$ we have $x_j<y_j<x_{j+1}$ for $j<N$ and $x_N<y_N$. Otherwise take $j$ maximizing $y_j-x_{j+1}$ over $j<N$, with maximum nonnegative. For all $l<N$, $\theta(y_j-y_l)\ge\theta(x_{j+1}-x_{l+1})$. The unmatched terms differ by strictly more than $-2\pi$. Therefore $2\pi(I_j^{(p+1)}-I_{j+1}^{(p)})>-2\pi$, impossible since $I_{j+1}^{(p)}-I_j^{(p+1)}=1$. This proof is only for adjacent labels.

## Why the nearest-neighbor form factor fixes all phases

We use the normalized Bethe density determinant in KMS (6), also [Sato et al. (76)–(78)](https://arxiv.org/pdf/1602.08329v2). Its sign matters. Here we prove strict positivity between adjacent states in that convention. In particular imposing positive real consecutive matrix elements on the Bethe rays specifies the superposition up to an irrelevant common phase. No non-adjacent determinant needs to be divided by potentially zero cross differences.

Set $K_{ij}=2c/((x_i-x_j)^2+c^2)$,
$$
d_j=\frac{\prod_a(y_a-x_j)}{\prod_{a\ne j}(x_a-x_j)}.
$$
Interlacing makes every $d_j>0$. Partial fractions give
$\prod_a (y_a-z)/(x_a-z)=1+\sum_j d_j/(x_j-z)$
and $\sum d_j=\sum(y_j-x_j)=q$. Inserting $z=x_i-ic$ gives twice the imaginary part equal to $-(Kd)_i$. Consequently the matrix in the numerator of KMS (6) has, for $i,j<N$,
$$
U_{ij}=d_i(K_{ij}-K_{Nj})-\delta_{ij}(Kd)_i .
$$
Let $M=\operatorname{diag}(Kd)-\operatorname{diag}(d)K$. Its columns sum to zero. For its first $N-1$ principal block $M'$,
$$
-U=(I+d_{<N}\mathbf1^t/d_N)M'.
$$
Also $M\operatorname{diag}(d)$ is the symmetric graph Laplacian on the complete graph with positive edge weights $d_i d_j K_{ij}$. Its deleted minor is positive definite by the sum-of-squares form. Thus $\det(-U)>0$, and $\det U$ has sign $(-1)^{N-1}$. The cross product $\prod_{a,j}(y_a-x_j)$ has sign $(-1)^{N(N-1)/2}$. Together with $P_p-P_{p+1}=-q$ and $(-1)^{N(N+1)/2}$ these signs multiply to $+1$. The Gaudin determinants are positive by the Hessian argument.

For diagnostic purposes, putting $V(x)=\prod_{i>j}(x_i-x_j)/\sqrt{(x_i-x_j)^2+c^2}$ (product of ratios), the matrix tree theorem gives
$$
F_{p,p+1}=\frac{q^2 V(y)}{V(x)\sqrt{\det G(x)\det G(y)}\prod_j d_j}
\sum_{T}\prod_{\{i,j\}\in T}K_{ij}\prod_j d_j^{\deg_T(j)-1}.
$$
The sum runs over all labelled spanning trees. With $qm$ in place of $q$ the algebra applies also to non-adjacent labels **when all cross differences are nonzero**, but the weights need not be positive. We make no assertion that these cross products stay nonzero generally. The defining matrix elements always use the states themselves.
