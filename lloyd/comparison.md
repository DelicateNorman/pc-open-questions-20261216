# A strong-pinning window (partial result for review)

**Claim.** With [the statement's conventions](statement.md), fix the graph,
$0<p\le1/2$ and any compact set of real symmetric matrices invariant under
a fixed transitive automorphism group. There exists $t_0>0$ such that for
all $0<t<t_0$ and all $H$ in that set,
$$
 S_{r_*(p)}(t,H)< A(t,H)< S_1(t,H).
$$
We allow the auxiliary point $H=0$. This includes the path of fixed
$E,\lambda$ as $\epsilon\to\infty$. There is no uniformity in the graph,
no control of unbounded $H$ and no assertion about removal of pinning.

Use the expansions in [Anderson](anderson.md) and [pinned field](pinned.md).
Write $r=r_*(p)$ and suppress the site index. We compare $F(x,u)$ to
$B_r(u)$ and $B_1(u)$, for $0<u$ and $0\le x\le\min(u,1)$.

## Scalar order from Sabot [1, (5.5)–(5.6)]

The densities of $T/r$ and $U$ have ratio
$\Gamma(p)r^{1-p}(1+v)e^{-rv}$ at $v>0$. For $r\ge1$ this is strictly
decreasing and the first law gives strictly larger expectation of
$\chi$, so the unique matching $r$ is below one. At matching it starts
below one, rises above one, then falls below one: a single crossing would
contradict equality of the means, and the log derivative is $1/(1+v)-r$.
After applying the decreasing bijection $\chi$, the density of $\chi(U)$
minus that of $\chi(T/r)$ has successive signs $+,-,+$. For a strictly
convex continuous function on $[0,1]$, subtract the secant through the
two crossings. The affine term integrates to zero against this difference
and the remaining integral is strictly positive.

In particular for $u>1$,
$\mathbb E\chi(uU)>B_r(u)$. Indeed the transport
$k=\chi(u\chi^{-1}(y))$ satisfies
$(1-k)/k^2=u(1-y)/y^2$ and $0<k<y$ in the interior.
Differentiation gives
$$
 k'=\frac{k(1-k)(2-y)}{y(1-y)(2-k)},\qquad
 k''=\frac{2k(1-k)(y-k)(4-k-y)}
 {y^2(1-y)^2(2-k)^3}>0 .
$$
It extends continuously to both endpoints. At $u=1$ we have equality.

## Extremes at fixed $u$

$F$ is strictly decreasing in $x$: for each $0<Z<1$ the derivative of
the expression inside the average (including the added $x$) is
$1-(a/a'+a'/a)/2<0$, where $a=\sqrt{1-xZ}$,
$a'=\sqrt{1+(u-x)Z}$. This pointwise argument does not need a uniform
derivative at the boundary. Rationalizing the square roots gives
$$
 F(0,u)=\mathbb E\chi(uZ),\qquad
 F(u,u)=2-\mathbb E\chi(-uZ)\quad(0<u\le1),
 \qquad F(1,u)=\mathbb E\chi(uU)\quad(u\ge1).
$$
For the last equality combine the added $1$ with the integrand and
factor out $1-Z$; $U$ has the law of $Z/(1-Z)$.
Use the same formula for $\chi$ on $[-1,\infty)$, where it is continuous
and strictly convex by composition of a decreasing strictly convex
reciprocal with an increasing concave square root.

For the upper comparison, an independent mean-one exponential $J$ gives
$ZJ$ the law of $T$: change variables from independent unit-rate gamma
variables of shapes $1-p,p$ to their first proportion and sum.
Conditional strict Jensen gives $F(0,u)<B_1(u)$.
For $0<u<1$, $F(u,u)$ is strictly concave in $u$, while $B_r$ is strictly
convex. Their endpoint values agree: one at zero, and the calibrated mean
at one. Thus $F(u,u)>B_r(u)$. For $u>1$ the transport above gives the
strict lower comparison. The only possible equality in $F(x,u)\ge B_r(u)$
is $x=u=1$.

Since $b u_j$ are nonnegative weights summing to one, the upper linear
gap is always positive. The lower linear gap is positive if any off-diagonal
entry in row $o$ of $K$ is nonzero, since then $x_j<1$. Otherwise by
transitivity $K$ is scalar. For $H=dI$, $x_o=1$ and $u_o=1+d^2$, so
equality in the lower linear gap requires $H=0$.

## The degeneracy

At $H=0$ there is just a scalar observation and scalar pin, irrespective
of the number of vertices. By Sabot [1, Lemma 4, (5.4)] with
$c=t/(1+t)$,
$$
 A=\mathbb E(1-c\chi(U))^{-p},\qquad
 S_r=\mathbb E(1-c\chi(T/r))^{-p}.
$$
For direct changes of variables see [the scalar identities](scalar.md).
The terms linear in $c$ cancel exactly. The coefficient of $t^2$ in
$A-S_r$ is
$$
 C_A(0)-C_r(0)=\frac{p(p+1)}2
 \left(\mathbb E[\chi(U)^2]-\mathbb E[\chi(T/r)^2]\right)>0
$$
by the strict secant argument, with a uniform Taylor remainder since
$0<\chi\le1$. If the claimed window failed, one could take a violating
sequence with $t\downarrow0$ and $H$ converging in the compact set.
Continuity and the first-order gaps exclude the upper violation and
force the limiting matrix to be zero for a lower violation. Along such
a sequence the lower linear gap is nonnegative at every term, the
quadratic coefficient difference tends to the strictly positive one
above, and the remaining error is $o(t^2)$ by the off-diagonal estimate.
This is a contradiction.
