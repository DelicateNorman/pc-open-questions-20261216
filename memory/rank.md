# A sufficient condition without positive hidden transitions

**Claim for review.** For any fixed stationary finite-alphabet process of finite real Hankel rank, the conditional mutual information (CMI) of two arbitrary finite flanks given the intervening word decays exponentially in its length, uniformly in the flank lengths. No temporal dynamics, ergodicity, positivity, or nonnegative realization is needed. The constants can depend on the process. In particular this includes every fixed finite-state edge-emitting hidden Markov law, even when transition or emission probabilities can vanish.

We prove the claim directly. The key is to apply a submultiplicative estimate to an observable representation, not necessarily to a given hidden presentation. See [the nonuniformity example](limits.md) before interpreting the rate.

## Fixed windows force a contraction

Write $p(u)$ for a cylinder probability, including $p(\varnothing)=1$. The Hankel matrix has entries $p(uv)$ indexed by finite words $u,v$. Suppose its rank is $d$. Rank one gives $p(uv)=p(u)p(v)$ and the result is immediate. Otherwise choose words $u_i,v_j$, $1\le i,j\le d$, with $H=(p(u_i v_j))$ invertible. Put
$$
H_w=(p(u_i w v_j)),\qquad T_w=H_w H^{-1}.
$$
Then $T_{\varnothing}=I$ and $T_{wx}=T_w T_x$. Indeed the coefficients of row $u$ in the chosen row basis are $(p(u v_j))_j H^{-1}$. Apply this to the rows $u_i w$ and columns $x v_j$.

Let $Q(M)$ be the sum of the absolute values of all two-row, two-column minors. By Cauchy–Binet and the triangle inequality $Q(MN)\le Q(M)Q(N)$, also for rectangular matrices. Therefore
$$
F_n=\sum_{|w|=n}\sqrt{Q(T_w)},\qquad F_{n+m}\le F_n F_m .
$$
A strict certificate $F_k<1$ for one $k\ge1$ implies exponential decay by writing $n=ak+r$, $0\le r<k$. If $F_k=0$ the sequence is eventually zero.

Why must a certificate exist? Take fixed windows of lengths $l=\max_i |u_i|$ and $r=\max_j |v_j|$ immediately before and after a word $w$ of length $n$. For $p(w)>0$, let $D_w$ be the total variation distance between their conditional joint law and the product of their conditional marginals. Each entry of $H_w/p(w)$ is a conditional probability of a left suffix and a right prefix, by stationarity. It differs by at most $D_w$ from the corresponding entry of a rank-one probability table. All entries are in $[0,1]$, so each normalized minor has magnitude at most $4D_w$. For $p(w)=0$, $H_w=0$; no division is required. With $m=\binom d2$, Pinsker in nats and Jensen give
$$
F_n\le 2m\sqrt{Q(H^{-1})}\sum_w p(w)\sqrt{D_w}
\le 2m\sqrt{Q(H^{-1})}\,(I_{l,r}(n)/2)^{1/4},
$$
where $I_{l,r}(n)$ is the CMI of these windows.

For a stationary process let $h_j=H(X_{j+1}\mid X_1,\ldots,X_j)$ for $j\ge0$. This sequence decreases and is bounded between 0 and $\log q$, where $q$ is the alphabet size. Entropy differences give
$$
I_{l,r}(n)=\sum_{i=0}^{r-1}(h_{n+i}-h_{n+l+i}),\qquad
\sum_{n\ge0} I_{l,r}(n)\le lr\log q .
$$
Consequently $F_n\to0$, which proves the existence of a strict finite certificate. For instance with $B=2m\sqrt{Q(H^{-1})}$ one may search up to any integer $N>8 B^4 lr\log q$ for an index $1\le k\le N$ with $F_k<1/2$. This can be a very loose bound. Finite rank itself is a hypothesis; testing finitely many minors does not prove it.

## From the certificate to arbitrary flanks

Use the empty word and all single letters as row and column tests, forming $G_w=(p(u w v))_{u,v\in\{\varnothing\}\cup\Sigma}$. By the row basis argument $G_w=L T_w R$ with fixed matrices
$$
L=(p(u v_j))_{u,j}H^{-1},\qquad R=(p(u_i v))_{i,v}.
$$
Conditional dependence of the two single letters is measured by minors involving the empty row and column. If $D'_w$ denotes the corresponding conditional total variation distance then
$$
p(w)^2 D'_w=\tfrac12\sum_{x,y\in\Sigma}|p(xwy)p(w)-p(xw)p(wy)|
\le \tfrac12 Q(G_w).
$$
The entropy difference of two distributions at total variation distance $t$ on $q^2$ points is at most $h_{\rm bin}(t)+t\log(q^2)\le (2+2\log q)\sqrt t$. This follows by maximal coupling and conditioning on a mismatch, with $-t\log t\le\sqrt t$ and $-(1-t)\log(1-t)\le t$. Hence
$$
h_n-h_{n+1}=I_{1,1}(n)\le(2+2\log q)\sqrt{Q(L)Q(R)/2}\ F_n.
$$
Finally for any positive $a,c$ the earlier identity telescopes to
$$
I_{a,c}(n)=\sum_{i=0}^{a-1}\sum_{j=0}^{c-1} I_{1,1}(n+i+j).
$$
An exponential bound on the summand is summable over the entire quadrant with the same exponential rate in $n$. This proves uniformity over finite flanks and the limit to half-lines.

The certificate implication alone also works for any representation $p(w)=\alpha T_w\beta$ with $T_w$ a product of fixed letter matrices: take rows $\alpha T_u$ and columns $T_v\beta$ in $L,R$. The proof of **existence** used a minimal rank basis. A hidden Markov model with $s$ states has rank at most $s$ by factoring through its boundary state.
