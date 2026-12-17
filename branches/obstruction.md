# A two-end obstruction to Hirota's three-soliton condition

Proposed partial result for review, 2026-12-17 UTC.

In the convention of [Shi, arXiv:2611.22194v1, (1.1)](https://arxiv.org/pdf/2611.22194v1), let $P$ be a nonzero even polynomial on $\mathbb C^2$, meaning $P(-z)=P(z)$. The three-soliton polynomial is
$$
S_3=\sum_{\sigma_i=\pm1} P(\sigma_1p+\sigma_2q+\sigma_3r)
 \prod_{i<j}P(\sigma_i p_i-\sigma_j p_j),\quad (p_1,p_2,p_3)=(p,q,r).
$$
The three additional sign factors in the source multiply to one. No divisions by phase denominators are used.

**Proposition.** Suppose a nonlinear irreducible plane curve has two nonparallel affine asymptotes, neither through zero. Here in linear coordinates the two branches can be written as $p=(T,a+o(1))$ and $q=(b+o(1),cT)$, with $ab\ne0$, as $T\to+\infty$, for generic nonzero $c$. Then $S_3$ cannot vanish identically for three independent points on that curve.

In fact choose linear coordinates parallel to the two asymptotes; no translation of the origin is allowed. Let $d$ be the total degree with top homogeneous polynomial $P_d$, and put
$$
P(u,v)=u^m A(v)+\text{lower powers of }u
       =v^n B(u)+\text{lower powers of }v
$$
with $A,B$ nonzero. Fix $r=(x,y)$ on the curve. Divide $S_3$ by $T^{2d+m+n}$. By simultaneous sign reversal we may take $\sigma_3=+1$ and double, writing the other signs as $\epsilon,\eta$. The sum factor and the $(1,2)$ factor give
$$P_d(\epsilon,\eta c)P_d(\epsilon,-\eta c)=P_d(1,c)P_d(1,-c)$$
in the limit after division by $T^{2d}$. Here evenness ensures $d$ is even. Both polynomials in $c$ are nonzero. The other two factors obey
$$
T^{-m}P(\epsilon p-r)=T^{-m}P(p-\epsilon r)\longrightarrow A(a-\epsilon y),\qquad
T^{-n}P(\eta q-r)\longrightarrow c^n B(b-\eta x).
$$
Consequently the limit is
$$
2c^n P_d(1,c)P_d(1,-c)
[A(a-y)+A(a+y)] [B(b-x)+B(b+x)] . \tag{*}
$$
If the first bracket were the zero polynomial, $A$ would be odd about $a$, whereas $A(-v)=(-1)^m A(v)$. Combining these reflections would give $A(v+2a)=(-1)^{m+1}A(v)$ and hence the nonzero period $4a$. A polynomial with a nonzero period is constant, and no nonzero constant is odd about $a$. Likewise for $B$ at $b$. Both coordinate projections of the curve are nonconstant and the curve is irreducible, so $r$ can be chosen avoiding both finite sets of forbidden coordinates. Choose $c$ avoiding the finitely many forbidden slopes. This makes (*) nonzero, proving the assertion.

**Application.** For $uv+u+v+h=0$, $h\ne1$, one can take
$p=(T,(1-h)/(1+T)-1)$ and $q=((1-h)/(1+cT)-1,cT)$, so $a=b=-1$. Both coordinates of $r=(t-1,(1-h)/t-1)$ vary. This rules out every degree in §10 Open Case (1) of [Shi](https://arxiv.org/pdf/2611.22194v1), not just the small degrees of Proposition 8.5, without assuming simplicity or $P(0)=0$. For the cylinder in more variables restrict to a linear graph $(u,v,\xi u+\eta v)$ on which $P$ is not identically zero; such graphs cover all points with $(u,v)\ne(0,0)$, as in Lemma 8.1. The restriction is even and inherits the polynomial identity. The normal form covers $uv+\alpha u+\beta v+\gamma$ with $\alpha\beta\ne0$, $\gamma\ne\alpha\beta$ after linear scaling.

**Limits.** This does not address arbitrary plane curves or all componentwise higher-soliton conditions. It says nothing for the reducible $h=1$. For the centered hyperbola $uv=1$, the example $P=uv(uv-1)(uv-2)$ has $A(v)=v^3$, $B(u)=u^3$ and both brackets vanish. For the shallow-water curve $(u^2+1)v+u=0$, the horizontal asymptote is $v=0$ and $P=u[(u^2+1)v+u]$ has $A(v)=v$; the first bracket vanishes. These are genuine positive examples [Shi, arXiv:2611.04953v1, Theorem 9.14; arXiv:2611.22194v1, Proposition 9.25]. Taking the slope $c=1$ indiscriminately would also be invalid when $P_d(1,1)=0$.

Related work: [Shi, arXiv:2612.20393v1, §10.3](https://arxiv.org/pdf/2612.20393v1) and [H. C. Jung, Zenodo 24983284](https://doi.org/10.5281/zenodo.24983284) (DataCite abstract) discuss the open case or finite tests. This uses two distinct infinity directions, rather than three momenta on a common end.
