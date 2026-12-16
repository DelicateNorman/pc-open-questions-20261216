# A dynamical case that does not require finite rank

Consider the following subclass of the [problem](statement.md). Each length-$r$ interval has an independent rate-one clock. At a ring replace **all** its symbols by a fresh independent draw of a vector with law $\mu$ on $\Sigma^r$. The components of the vector may be dependent. Require $\delta=\min_s\mu(s)>0$. For $r=1$ the stationary law is product; take $r\ge2$ below.

All finite rings of size greater than $2r$ are irreducible: a sequence of writes covering every site can use the desired final pattern in every interval. The same holds using only internal clocks on any segment of length at least $r$. Coupling all initial states with the same clocks and marks, the total variation error at time $t$ is at most $N e^{-rt}$, by the probability some site was not written.

At stationarity, independently at each starting position $j$, take the age $T_j$ of its latest clock event and the corresponding mark $M_j$. Ages are independent exponentials and independent of the marks. Site $i$ reads the indicated component of the mark with least age among starts $i-r+1,\ldots,i$. This constructs both the finite ring and infinite-line laws; fixed windows agree once the ring is sufficiently large. Every finite pattern has positive probability. Ages are just an integration device, not additional physical spins; we condition only on the full visible buffer.

## Bound uniform in both exterior lengths

Fix $B=X_1,\ldots,X_\ell=b$. The conditional law of the ages relative to their product law has density proportional to
$$
\prod_{j=2-r}^{\ell} h_j(T_{j-r+1},\ldots,T_{j+r-1}).
$$
Here $h_j$ is the marginal probability under $\mu$ of the entries of $b$ assigned to mark $j$, or one if there are none. This factorization follows by integrating out independent marks. Each factor is in $[\delta,1]$, and uses at most the displayed ages because the sites to which $j$ can contribute lie in $[j,j+r-1]$.

For $\ell\ge3r-3$, no mark can feed both exterior windows. Given the ages and $b$, the marks remain independent after the individual restrictions. The left output law uses only ages through $r-1$: even when a left mark contributes to the buffer, it can contribute no farther than that. Similarly the right output law uses only ages from $\ell-2r+3$ onward. Thus conditional data processing bounds the flank CMI at this $b$ by the mutual information between these two age regions under the tilted law.

Group the ages into blocks of $L=2r-2$ consecutive starts, ending block zero at $r-1$. Each factor meets at most two consecutive blocks. At most $L$ factors cross any cut, so each resulting pair interaction lies in $[\epsilon,1]$, $\epsilon=\delta^L$. Conditional on $b$, the block process is a possibly inhomogeneous Markov chain. Indeed one can work on any enclosing finite string of blocks, integrating all factors on the right into a message. Its transition kernel from block $i$ to $i+1$ has the form
$$
P_i(x,dy)=\frac{g_i(x,y)\nu_i(dy)}{\int g_i(x,z)\nu_i(dz)},\qquad
\epsilon\le g_i\le1 ,
$$
where $\nu_i$ is a probability measure incorporating the next block's internal factors and its right message. The kernel density relative to $\nu_i$ lies between $\epsilon$ and $1/\epsilon$.

First, the information across one step is at most $\log(1/\epsilon)$: the mean relative entropy against $\nu_i$ bounds that against the output marginal, by the relative entropy chain rule. Each further step contracts information by at least the factor of loss $\epsilon$: write the kernel as a mixture of a fresh sample from $\nu_i$ with probability $\epsilon$ and a residual channel. Revealing the independent mixture coin and applying data processing gives the upper multiplier $1-\epsilon$.

There are $\ell-3r+3$ unused age indices between the two separating regions. Enlarge the right region to begin at the start of its first intersected block. The first step plus $\lfloor(\ell-3r+3)/L\rfloor$ further steps therefore give
$$
I(A:C\mid B)\le
\log(1/\epsilon)\,(1-\epsilon)^{\lfloor(\ell-3r+3)/L\rfloor}.
$$
This holds pointwise for each $b$ before averaging. For smaller gaps one may bound by $H(B)+I(A:C)\le (\ell+r-1)\log|\Sigma|$, since removing $r-1$ symbols at the end of $A$ (or all if shorter) separates the remaining flank from $C$ unconditionally.

## An infinite-rank stationary law in this class

Set $r=2$. A clock at $j$ writes independent bits at $j,j+1$ with respective probabilities of one $3/4,1/4$. Conditional on all ages the observed bits are independent. For $F(x)=2x-1/2$,
$$
\mathbb E[F(X_i)\mid T]=\mathbf1\{T_i<T_{i-1}\},\qquad
s_n=\mathbb E\prod_{i=1}^n F(X_i)=1/(n+1)! .
$$
All $n+1$ ranks of the ages are exchangeable; exactly one ordering works. The matrix $(s_{i+j})_{0\le i,j<d}$ is obtained by linear combinations of Hankel rows and columns: weight each word by the product of its $F$ values. Multiply row $i$ by $(i+d)!$. The column indexed by $j$ then evaluates a monic polynomial of degree $d-j-1$ at $i$. Reversing columns gives a Vandermonde determinant. In particular
$$
\det(s_{i+j})_{i,j<d}=(-1)^{d(d-1)/2}\prod_{i=0}^{d-1}\frac{i!}{(i+d)!}\ne0 .
$$
So the observable Hankel rank is infinite. The [rank theorem](rank.md) alone would not cover even this rapidly mixing example.

A simpler bound here is $I(A:C\mid B)\le(\log 2)(2/3)^\ell$. The age chain conditioned on $b$ has just one factor per bond, the observed bit likelihood in $[1/4,3/4]$. Its transition kernels thus have a common component of mass at least $1/3$ independently of the right message. The chain runs from $T_0$ through $T_\ell$ with $\ell$ steps. At fixed $b$, all left outputs strictly before 0 are independent of $T_0$, leaving at most the entropy of $X_0$ as input information. Use the same contraction argument. [clocks.py](clocks.py) independently checks the priority law against the generator. [overlap.py](overlap.py) also checks a correlated three-site example.
