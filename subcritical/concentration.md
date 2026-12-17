# Which part of critical energy survives at lower powers?

This is a partial result for the [gap problem](statement.md), not an assumption that all weak limits admit the sequences considered here. We use reference variable $x$ and deformed variable $y$, Lebesgue volume, Frobenius norms, and $J_f=\det Df$. The factor two is the one in the critical inverse-variation theory of Barchiesi, Henao, Mora-Corral and Rodiac [3,4 in the problem]. Here we isolate that cost on sets shrinking in **reference volume** to compare different exponents.

## Hypotheses and conclusions

Let $\Omega,Y$ be bounded Lipschitz domains in three dimensions. Let $u_j:\overline\Omega\to\overline Y$ be orientation-preserving bi-Lipschitz homeomorphisms with fixed boundary values. No common Lipschitz bound is assumed. Suppose
$$
 u_j\rightharpoonup u\text{ in }H^1,\qquad
 \sup_j E_2(u_j)<\infty,\qquad E_2(u)<\infty,
$$
using the same positive convex $H$ and convention on nonpositive determinants as in the problem. Assume $u$ is injective off a null set. Use its geometric inverse $w$ on the image of an injective full-measure set of approximate differentiability with positive Jacobian, covered by countably many Lipschitz pieces. We show below that this image is $Y$ modulo null sets and $w\in BV(Y)$. Put $D=|D^s w|(Y)$, the total variation of the part of its distributional derivative singular to volume.

**Theorem.** Pass to any subsequence along which both energy terms have limits. Write
$$
 A=\lim_j\int |Du_j|^2-\int |Du|^2-2D,\qquad
 B=\lim_j\int H(J_{u_j})-\int H(J_u).
$$
Then $A,B\ge0$. For each fixed $1<p<2$,
$$
 0\le\liminf_j(E_p(u_j)-E_p(u))\le
 \limsup_j(E_p(u_j)-E_p(u))
 \le B+|\Omega|^{1-p/2} A^{p/2}.                         \tag{1}
$$
In particular, if $E_2(u_j)\to E_2(u)+2D$, the whole sequence recovers $E_p(u)$ and $u_j\to u$ strongly in $W^{1,p}$. The volumetric densities converge in $L^1$. Thus such a target cannot have energy strictly less than the homeomorphism infimum in the problem. The fixed $p$-cap is automatic eventually if $E_p(u)<C$; this holds for any candidate minimizer in the question since $E_p(b)<C$.

## The inverse and the Jacobians

By superlinearity at infinity the $J_{u_j}$ are uniformly integrable. On a further subsequence they converge weakly in $L^1$ to $\theta\ge0$ and $u_j\to u$ almost everywhere by compactness. Convex integral lower semicontinuity applied to $H$ extended by infinity at and below zero gives $\int H(\theta)<\infty$, so $\theta>0$ almost everywhere. The area formula and ordinary inverse derivative give for $w_j=u_j^{-1}$
$$
 \int_Y |Dw_j|=\int_\Omega |\operatorname{adj} Du_j|
 \le \int_\Omega |Du_j|^2 .
$$
Here $\operatorname{adj} M$ is the transpose of the cofactor matrix. Boundedness of $\Omega$ and $BV$ compactness give, after extraction, $w_j\to w_*$ in $L^1(Y)$ and a.e. For bounded continuous tests,
$$
 \int_\Omega \varphi(x)\psi(u(x))\theta(x)\,dx
 = \int_Y \varphi(w_*(y))\psi(y)\,dy.
$$
Indeed this holds at index $j$ with $J_{u_j}$ and $w_j$, and the change in the bounded factor on the left tends to zero against the uniformly integrable weights. Equality of finite graph measures gives the same identity for bounded Borel tests (work on the compact closures).

The pushforward of $\theta\,dx$ under $u$ is therefore volume on $Y$. On the injective Lipschitz pieces, the area formula gives pushforward density $\theta/J_u$ evaluated at the geometric inverse, zero off the geometric image. These pieces can be taken disjoint and measurable; equivalently one may exhaust by compact pieces up to a null set. This proves full image modulo null sets, $\theta=J_u$ a.e., and $w_*=w$ by the joint graph identity. The argument identifies every subsequential limit, so $w_j\to w$ in $L^1$ and $J_{u_j}\rightharpoonup J_u$ in $L^1$. Convexity yields $B\ge0$. See also [4, §3] for the inverse compactness method.

## Concentration in reference space

For a matrix $M$ with singular values $\sqrt a\ge\sqrt b\ge\sqrt c$,
$$
 2|\operatorname{adj}M|\le |M|^2+c\le |M|^2+|\det M|^{2/3}.
$$
Indeed $(a+b+2c)^2-4(ab+ac+bc)=(a-b)^2+4c^2$. Let $Z$ be a Borel null carrier of $|D^s w|$ in $Y$. Choose decreasing relatively open neighborhoods $V_m$ of $Z$ with $|V_m|\to0$. For $S_{j,m}=u_j^{-1}(V_m)$, the inverse formula, the inequality above and Hölder give
$$
 \int_{S_{j,m}}|Du_j|^2
 \ge 2\int_{V_m}|Dw_j|-|\Omega|^{1/3}|V_m|^{2/3}.
$$
The $\liminf$ of the variation integral is at least $|Dw|(V_m)\ge D$ by lower semicontinuity on open sets. Furthermore
$$
 |S_{j,m}|\le
 \frac{\sup_i\int H(J_{u_i})}{\inf_{0<t<\delta}H(t)}
 +|V_m|/\delta
$$
by splitting at determinant $\delta>0$. Sending first $m\to\infty$ and then $\delta\downarrow0$ shows that these volumes vanish uniformly in $j$. Choosing $m=m(j)\to\infty$ slowly enough gives sets $S_j$ of vanishing volume with
$\liminf\int_{S_j}|Du_j|^2\ge2D$.
For example, for each $m$ use its bound with an additional error $1/m$ after a sufficiently large index, taking the successive starting indices strictly increasing.

Set $F_j=1_{\Omega\setminus S_j}Du_j$. Then $F_j\rightharpoonup Du$ in $L^2$ since the deleted part tends weakly to zero by Cauchy–Schwarz and absolute continuity of the test norm. Consequently
$$
 0\le\limsup_j\|F_j-Du\|_2^2\le A.
$$

## Subcritical comparison

For fixed $p<2$, the deleted part tends to zero strongly in $L^p$, by the bound $|S_j|^{1-p/2}\|Du_j\|_2^p$ on its $p$-power integral. For $A=0$ this already gives strong convergence of the gradients. For the upper bound when $A>0$, put $s=p/2$, $h=A/|\Omega|$ and $z=|Du|^2$. Use the tangent inequality for $t^s$ at $z+h$:
$$
 |F_j|^{2s}\le (z+h)^s+s(z+h)^{s-1}
 [2 Du:(F_j-Du)+|F_j-Du|^2-h].
$$
The integrated linear term tends to zero by weak convergence. The scalar remainder
$(z+h)^s-s h(z+h)^{s-1}-z^s$ is at most $(1-s)h^s$: its derivative for $z>0$ is nonpositive by the tangent inequality for the **convex** function $z^{s-1}$ at $z+h$. The coefficient of the squared error is at most $s h^{s-1}$. The excess is therefore at most
$(1-s)|\Omega|h^s+s h^{s-1}A=|\Omega|^{1-s}A^s$.
The lower bound follows by weak lower semicontinuity of the gradient norm and $B\ge0$.

If the critical bound is saturated, every extraction of converging energy terms has $A=B=0$. We obtain strong $W^{1,p}$ convergence (the maps themselves converge by compactness). The determinants converge in measure by gradient convergence, so by continuity $H(J_{u_j})\to H(J_u)$ in measure. Nonnegativity and convergence of their integrals imply $L^1$ convergence, by applying the minimum identity for absolute differences on a.e. convergent subsequences.

**Sequence-free consequence.** Suppose $u$ is a minimizer on the larger class in the problem with $E_2(u)<\infty$, injective off a null set and with the full image and $BV$ inverse above. Define $d$ as the infimum of $\liminf E_2(u_j)-E_2(u)-2D$ over sequences as above, or infinity for no such sequence. If $d$ is finite, $d\ge0$ and the putative gap satisfies
$$
 0\le \inf_{\mathcal H_b}E_p-E_p(u)
 \le d+|\Omega|^{1-p/2}d^{p/2}.
$$
Indeed on a subsequence attaining each finite liminf we may further extract limits of both terms; $A+B$ equals that excess. Apply (1), then take the infimum. Even nonattained zero excess suffices to rule out a gap from that minimizer. We do not postulate $H^1$ regularity or existence of these recovery sequences for arbitrary minimizers.
