# A refinement of the single-vertex estimate

References as in the [question](statement.md). We follow Pei [1, Proposition 5.1, Eqs. (33)–(34)] for the star expansion and the family of odd sources. We retain a denominator via a weighted projection on degree-one sign functions. This note is for **unit** symmetric couplings only.

On a finite simple graph $H$, let
$$
 c_H(S)=\mathbb E_J\langle\sigma_S\rangle_{H,J}^2,\qquad
 \sigma_S=\prod_{x\in S}\sigma_x .
$$
Use the finite-graph Gibbs law with no field or pinned spins (the graph itself may be a torus). Delete a vertex $u$ with $D$ incident edges to $y_i$, and freeze all couplings except their independent signs $\epsilon_i$. Write $\mu$ for the Gibbs expectation on $H-u$. For an odd set $B$ off $u$ and $h=\beta\sum_i\epsilon_i\sigma_{y_i}$,
$$
 \langle\sigma_u\sigma_B\rangle_H=\frac{f(\epsilon)}{\mu(\cosh h)},\qquad
 f(\epsilon)=\mu(\sigma_B\sinh h)
 =\sum_{|A|\text{ odd}}\epsilon_A\,s_{|A|}\,\mu(\sigma_{B\triangle\partial A}).
$$
Here $A\subseteq\{1,\ldots,D\}$, $\epsilon_A=\prod_{i\in A}\epsilon_i$, $\partial A=\{y_i:i\in A\}$, and $s_j=\sinh^j\!\beta\,\cosh^{D-j}\!\beta$. Expand the product of exponentials to obtain this identity.

## Keeping a denominator

Set $t=12/7$. Use $P$ for orthogonal projection onto the span of the individual signs, with uniform expectation $\mathbb E_\epsilon$ as inner product. For $D\ge2$ we prove
$$
 \mathbb E_\epsilon \frac{f^2}{\mu(\cosh h)^2}
 \ \le\ q_D\|Pf\|_2^2+t\|(I-P)f\|_2^2,\qquad
 q_D=t-\frac1{M_D},
$$
where, for an independent sum $S_j$ of $j$ fair signs with $S_0=0$,
$$
 k(z)=\frac1{1+z+z^2/3},\qquad
 M_D=\mathbb E\frac1{t-k(\beta^2 S_{D-2}^2)}.
$$
In particular $0\le q_D\le1$.

Jensen's inequality and the nonnegative Taylor coefficients of $\cosh^2 h=(1+\cosh 2h)/2$ give
$$
 \mu(\cosh h)^{-2}\le\mu(\operatorname{sech}^2 h)
 \le\mu(k(h^2)).
$$
The left side denotes the inverse square of the expectation. For any **fixed** cavity spin configuration, replace $\epsilon_i$ by $\epsilon_i\sigma_{y_i}$. This preserves the uniform law and the linear subspace, so $f$ can be treated as an arbitrary function of the signs. Now $h=\beta S_D$, $S_D=\sum_i\epsilon_i$.

Write $p=t-k(\beta^2 S_D^2)>0$. For every vector $b$ of Euclidean norm one, weighted Cauchy–Schwarz gives
$$
 |\mathbb E_\epsilon [f(\epsilon)\,(b\cdot\epsilon)]|^2
 \le \mathbb E_\epsilon[p f^2]\, b^t M b,\qquad
 M=\mathbb E_\epsilon[\epsilon\epsilon^t/p] .
$$
The matrix has constant diagonal and constant off-diagonal. The latter is nonpositive: it equals
$$
 \frac{\mathbb E_\epsilon[(S_D^2-D)/p]}{D(D-1)}\le0
$$
because $\mathbb E S_D^2=D$ and $1/p$ is nonincreasing in $S_D^2$. Therefore a largest eigenvalue is attained in the direction $(1,-1,0,\ldots)/\sqrt2$. The squared linear function here equals twice the indicator of opposite first two signs; averaging $1/p$ conditionally on this event gives exactly $M_D$. Taking the supremum over $b$ gives $\|Pf\|_2^2\le M_D\mathbb E_\epsilon[p f^2]$. Subtract the resulting lower bound for the latter expectation from $t\|f\|_2^2$, then average over cavity spins. No independence of $f$ and the denominator has been assumed.

## Star mass

By sign orthogonality and averaging the frozen couplings,
$$
 c_H(\{u\}\cup B)
 \le \sum_{|A|\text{ odd}} w(A)c_{H-u}(B\triangle\partial A),\qquad
 w(A)=\begin{cases}q_Ds_1^2&|A|=1,\\t s_{|A|}^2&|A|\ge3.\end{cases}
$$
The old choice $w(A)=s_{|A|}^2$ for all odd $A$ follows directly from $\mu(\cosh h)\ge1$. Its total is $(\cosh(2\beta)^D-1)/2$. Use whichever entire bound has smaller total, including the old one at degrees 0 and 1 (empty sum if isolated). For $D\beta^2\le 309/500$, the [mass certificate](certificate.md) proves that there is always a choice with total at most $999/1000$. These weights depend on degree and temperature but not on $B$. That uniformity is what permits the [sum over vertices](balance.md).
