# Refinement: two exceptional bonds

The following sharpens (1) of [the connected estimate](connected.md). For every fixed $B>0$, uniformly in integers $1\le d\le B r^{2/3}$,
$$
 \log C_r(d) \le \log D_r+\tfrac d2\log(r/d)+O_B(d+\log r).
 \tag{1}
$$
Rounding up gives the same upper bound with $d$ replaced by real $z\in[1,B r^{2/3}]$, since the change in $d\log(r/d)$ is $O_B(\log r)$.

We use (2) there with the same $t=r^{-1/2}$ and $w=2th$. It suffices to prove (1) with $C_r(d)$ replaced by $E|R(a+w,b)|^r$. Indeed (2) then sums geometrically again, since the $r$th root of this upper bound divided by $r^{3/2}$ tends to $(6/e)^{3/2}$.

## Selecting the coordinates

Start with $H_0$ having diagonal $a$ and off-diagonals $u_i=b_i-\sqrt{\nu_i}$. For any real symmetric matrix $J$ let $E(J)=\|J\|_F^2-\|J\|_{\rm op}^2$ (squared distance to rank at most one). Choose a unit eigenvector $v$ for an eigenvalue $\lambda$ of largest modulus of $H_0$ and an index $j$ maximizing $v_j^2$. Let $I=\{j-1,j,j+1\}$ intersected with the sites, and $A$ consist of the at most two bonds incident to $j$. Then
$$
 X=\sum_{i\notin I}a_i^2+2\sum_{i\notin A}u_i^2\ \le K E(H_0).
$$
Indeed the off-band squared entries of $\lambda vv^T$ sum to at most $E(H_0)$, as $H_0$ is tridiagonal. If $\max v_i^2<1/6$, each row sees at most half the mass in band, so $\lambda^2\le2 E(H_0)$. Otherwise row $j$ gives $\lambda^2\sum_{i\notin I}v_i^2\le6 E(H_0)$. Thus in either case the squared mass of $\lambda vv^T$ outside $I\times I$ is at most $12 E(H_0)$. The triangle inequality gives the claim, since $X$ counts precisely the entries of $H_0$ outside that square.

Now form $H$ by using $b_i$ instead of $u_i$ on $A$ only, keeping the same diagonal. Write $S=\|H\|_F$, $E=E(H)$. The change has squared norm at most $4d$, hence
$$
 X\le K'(E+d).
 \tag{2}
$$
If both bonds exist then
$$
 b_{j-1}^2 b_j^2\le S^2 E.
 \tag{3}
$$
Indeed their product before squaring is the minor on rows $j-1,j$ and columns $j,j+1$. The sum of squares of all two-row two-column minors is $\sum_{i<k}\sigma_i^2\sigma_k^2\le S^2 E$ by Cauchy–Binet with singular values in decreasing order. We can sum upper bounds over all $j$ on the regions satisfying (2); no measurable selection is needed.

## Residual estimate

The trace bound now has a deficit:
$|\operatorname{Tr} H^3|\le S^2\sqrt{S^2-E}\le S^3-SE/2$.
For $S\ge\sqrt r$ we have
$$
 |R(a+w,b)|\le S^3-SE/4+K_B d S^2/\sqrt r.
 \tag{4}
$$
In fact, replacing $H$ by $H+\operatorname{diag}(w)$ in the trace costs $O_B((d/\sqrt r)(S^2+r))$ using $\|w\|_\infty\le12 d/\sqrt r$ and $|w|_2^2=O_B(r)$. On the exceptional bonds the centered term still requires subtracting $\nu_i$, at cost $O_B(dS)$. On the other bonds the missing term involves $2\sqrt{\nu_i}u_i$, at cost at most $K_B \sqrt d\, S\sqrt{E+d}$ by Cauchy–Schwarz and (2). This is at most $SE/4+O_B(d S)$.

For $S\le\sqrt r$ instead, use $\sqrt r$ as upper bound for $S$ before absorbing any errors. The three costs together are $O_B(d\sqrt r+\sqrt d\,r)=o_B(r^{3/2})$. Thus $|R|\le r^{3/2}(1+o_B(1))$, negligible for the moment since $(6/e)^{3/2}>1$.

## Integrating without a dimension-dependent power loss

Use Lebesgue coordinates $a_i$, $u_i$ off $A$ and $b_i$ on $A$. Their joint density for fixed $j$ is bounded above by
$$
 \exp(-S^2/4+O(d))
 \left[(1+S^2/d)(1+E/d)\right]^{d/2}.
 \tag{5}
$$
The ordinary centered chi density at $u$ is bounded by $K e^{-u^2/2}$ uniformly in integer $\nu\ge1$: substitute $b=\sqrt\nu+u$ in $2^{1-\nu/2} b^{\nu-1}e^{-b^2/2}/\Gamma(\nu/2)$, use $\log(1+u/\sqrt\nu)\le u/\sqrt\nu$ and $-u/\sqrt\nu\le1$, and Stirling at $\nu/2$. For an exceptional bond use $e^{-b^2/2+O(d)}\max(1,b^2/d)^{d/2}$ by the same density and $\nu\log(d/\nu)=O(d)$. For two exceptional bonds, bound the product of the maxima by $1+S^2/d+S^2 E/d^2$ using (3). This proves (5), including zero or one exceptional bond.

Fix a large constant $J$. On $\sqrt r\le S\le J\sqrt r$, raising (4) to power $r$ costs at most
$S^{3r}\exp(-E/(4J^2)+O_B(d))$.
The term $\tfrac d2\log(1+E/d)$ in (5) costs at most $E/(8J^2)+O_J(d)$. Use
$$
 \sup_{S>0} S^{3r}e^{-S^2/4}=(6r/e)^{3r/2},
 \qquad 1+S^2/d\le(1+J^2)r/d
$$
for large $r$. By (2) we still have a factor $\exp(-c_J X+O_J(d))$ with $c_J>0$. This integrates at cost $\exp(O_J(d))$ in all coordinates except the at most five inside $I\times I$, whose volume is at most $(2J\sqrt r)^5$. Summing over $j$ adds a factor at most $d$.

Finally when $S>J\sqrt r$, (4) bounds the power by $S^{3r}e^{O_B(d)}$. The logarithm of the square-bracket factor to power $d/2$ in (5) is at most $S^2/16+O(d)$ by $E\le S^2$. For $J$ sufficiently large,
$\sup_{S>J\sqrt r} S^{3r} e^{-S^2/8}\le(6r/e)^{3r/2}e^{-r}$
by direct maximization. The remaining $e^{-S^2/16}$ integrates at cost $e^{O(d)}$. Together the three ranges and Stirling prove (1).
