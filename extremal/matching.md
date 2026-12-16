# Matching the two parts without losing the strict inequalities

Assume $\delta=e^2-m^2-1/4>0$. Use the [pulse lemma](pulse.md) with $N=2k+1$. Fix integer $h\ge A+B+4$ and put $\sigma_i=2^{-hi}$, $1\le i\le N$, $\sigma=\sigma_N$. For real $\alpha\in S^{2k}$ define
$$
F(t)=\sum_{i=1}^N \alpha_i f(t/\sigma_i).
$$
The open intervals $(a\sigma_i/4,4L\sigma_i)$ are disjoint in $(0,1)$. All three bounds by $H$ persist because all quadratic expressions are convex combinations of their single-pulse counterparts, and the integral weights are invariant under dilation. Likewise $|d_F|\le5H$ and
$$
d_F(t)\ge\delta/4\quad(0\le t\le\sigma),\qquad
J_F(t)\ge(\delta/4)\min(t,\sigma).
$$

## Small late field

Set $b=\beta a\sigma$ with $0<\beta<1/4$ and $5H\beta\le\delta/20$. Then $F=0$ near and below $b$. For $b\le t\le1$,
$$
J_F(t)-J_F(b)\ge(\delta\sigma/8)(t-b).
$$
Indeed up to $\sigma$ integrate the lower bound for $d_F$, and beyond use $J_F(b)\le5Hb\le\delta\sigma/20$.

On $[b,1]$ let $\phi=\sqrt{X}F$, $X=x\sigma$. Choose $x>0$ with
$$
Hx<1/100,\qquad 20H^2x<\delta/16,\qquad 3H^2x<\delta/40,\qquad \delta x<1 .
$$
For example $\beta=\delta/(100H)$ and $x=\delta/(1024H^2)$ work since $H>\delta$.

Solve backwards:
$$
r(t)=1-X\int_t^1(s-t)r(s)|F'(s)|^2ds,\qquad
Q(t)=1-eX\int_t^1 r(s)^2 j_F(s)\,ds .
$$
Write $\eta=XH$. The first integral operator including $X$ has sup norm at most $\eta<1/100$. Its Neumann series first gives positivity ($|1-r|\le\eta/(1-\eta)$), then the sign and the equation yield $1-\eta\le r\le1$. Also $|Q-1|\le\eta$. Substituting 1 for $r$ inside both integrals therefore costs at most $\eta^2$ in $r$ and $2\eta^2$ in $Q$. It follows that
$$
|D'-X d_F|\le20\eta^2 .
$$
Indeed replacing $1-Q^2/r^2$ by $2(r-Q)$ costs at most $2\eta\cdot4\eta/(1-\eta)^2$ since $|r+Q-2r^2|\le4\eta$; replacing $r,Q$ in that linear expression costs $6\eta^2$ and setting the mass coefficient $r^2$ to one costs $2\eta^2$. Thus $D(t)-D(b)\ge X\delta\sigma(t-b)/16$ throughout.

Let $r_b,p_b,Q_b$ be the matching values. The affine backward extension has intercept
$$
\ell=r_b-bp_b=1-X\int_b^1 s r(s)|F'|^2ds .
$$
In particular $1-\eta\le\ell\le1$. The same substitution bounds give
$$
\ell-Q_b\ge X d_F(0)/2-3\eta^2>\delta X/10 ,
$$
since $F(0)=0$. This intercept, rather than $r_b$ alone, is needed in the next step.

## Early field: large charge with little weighted focusing

Write $u_*=\delta X<1$. Take $\omega=c u_*$, $T=d/u_*^2$, where $c,d>0$ satisfy
$$
(c+16/(c d^2))/e<1/200,\qquad 8m^2/(e c d)<1/100 .
$$
For instance $c=e/1024,\ d=2^{22}H/e^2$ work using $H\ge 1+e^2+m^2$.

Fix a smooth real bump supported strictly inside $(-1,0)$ with squared integral one, derivative squared integral below 16 and supremum below 2. Such a bump follows by shrinking and smoothing the zero extension of the normalized first Dirichlet sine (energy $\pi^2$, maximum $\sqrt 2$), then renormalizing. In $\tau=\log(t/b)<0$ use disjoint translates $A_i$ of the bump stretched by $T$, and let $G=\sum\alpha_i A_i$. Thus $\int G^2=T$, $\int G_\tau^2\le16/T$ and $|G|\le2$. Put
$$
\phi(t)=\sqrt{z/(e\omega T)}\,G(\tau)e^{-i\omega\tau},\qquad 0\le z\le2 .
$$
There are only finitely many supports, so this extends by zero smoothly near $0$ and $b$; the unweighted derivative norm need not be small.

The weighted energy per unit $z$ is
$$
P=\frac{1}{e\omega T}\int(G_\tau^2+\omega^2G^2)d\tau
\le\frac{\omega+16/(\omega T^2)}{e}<u_*/200,\qquad
m^2|\phi|^2\le8m^2/(e\omega T)<u_*/100 .
$$
In fact $\int_0^b t|\phi'|^2dt=zP$. On this interval solve backwards for $r$ from $r_b,p_b$. The equation is $(I+zK_0)r=\ell+tp_b$, where $K_0$ is the integral operator with kernel $(s-t)|\phi'_{z=1}(s)|^2$ for $s\ge t$ up to $b$. Its sup norm is bounded by $P$. Since $0.99<\ell\le\ell+tp_b\le1$, the Neumann bound gives $r>0.9$, hence $r\le1$ and $r\ge\ell-2P>Q_b+9u_*/100$. Also $\|\partial_z r\|_\infty\le P/(1-2P)$ by differentiation.

Integrating the charge equation forward from zero gives
$$
q(z)=\frac zT\int r(b\exp(\tau))^2 G(\tau)^2\,d\tau
$$
at $b$. Its derivative is at least $0.9^2-4P/(1-2P)>1/2$. It increases from 0 past $Q_b<1$. Hence the unique matching $z$ is continuous and even under $\alpha\mapsto-\alpha$ (the squared energy and current are even, and the root is simple).

On $[0,b]$ the current is nonnegative so $0\le Q\le Q_b$. Therefore $1-Q^2/r^2\ge r-Q>9u_*/100$, which exceeds the mass cost. The prescribed $D(0)=r(0)/p(0)$ is positive: $p(0)=\int_0^1 r|\phi'|^2>0$ since a nonzero charge is produced. Thus $D'>0$ early, and the late prefix bound gives strict admissibility everywhere. At $b$ the profiles vanish on a neighborhood, so the radius and charge solutions agree smoothly there. The full trace is odd and smooth in time; $r,p,Q,D$ are even. Only [the transverse conditions](jets.md) remain.
