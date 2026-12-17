# A packing majorant with an integrable exterior weight

Use coordinates and symbols from [the reduction](reduction.md).
For squared distance $v\ge0$ let
$$
 f(v)=2(1/2-v)_++2(1/6-v)_+-4(1/12-v)_+ .
$$
Here $x_+=\max(x,0)$. Equivalently this is the maximum of
$0,1-2v,\min(1,4/3-4v)$; it is nonincreasing.

## Local inequality

For any one-separated set and any center $y$,
$\sum_x f(|x-y|^2)\le1$. Translate $y$ to zero and keep just the
points with norm below $1/\sqrt2$. With the simpler weight $1-2v$
this follows immediately: the sum of squared norms of $n$ points
is at least $(n-1)/2$, by the pairwise variance identity.

The improved part can apply to only one point, of norm
$t<1/\sqrt6<1/2$. With no others the result is clear. Let the other
$k\ge1$ points have centroid $c$ and mean squared deviation $V$;
$V\ge(k-1)/(2k)$ by the same identity. By separation from the special
point $x_0$,
$V+|c-x_0|^2\ge1$. Thus their mean squared norm is at least
$$
 V+(\sqrt{1-V}-t)_+^2
 \ \ge\ \frac{k-1}{2k}+
 \left(\sqrt{\frac{k+1}{2k}}-t\right)^2 ,
$$
using $V<1/2$ and monotonicity of the first expression in $V$.
Their total weight is at most
$1-2(\sqrt{(k+1)/2}-\sqrt k\,t)^2\le1-2(1-t)^2$:
the bracket increases for real $k\ge1$ since $t<1/2$.
Finally $4/3-4t^2\le2(1-t)^2$ by completing the square.
This proves the inequality including the plateau where the special
weight is one.

## Rings and tail

At a center $y$, deduct the two endpoint weights from one to bound the
sum available to external particles. Average this inequality over the
azimuth of the circle of radius $h$ and height $a$ about the pair axis.
Write the resulting weight at $x$ as $K_{h,a}(x)$. A row $(h,a,w)$
of [the certificate](rings.txt) uses two circles at $\pm a$, even if
they coincide. Its cost **per endpoint** is
$$
 w\left(1-\sum_{e=\pm1} f(h^2+(a-e/2)^2)\right).
$$
Its contribution to the majorant for the **sum** of the two endpoint functions is
$w(K_{h,a}(x)+K_{h,-a}(x))$.

For the exterior, use $R=5/2$. Put
$$
 H(t)=\int_{t^2}^\infty f(v)\,dv
 =\sum_{(w,c)} w(c-t^2)_+^2,\qquad
 M=\int_{\mathbb R}H(t)\,dt=\frac{16}{15}\sum_{(w,c)} w c^{5/2},
$$
with pairs $(1,1/2),(1,1/6),(-2,1/12)$ in these sums.
The spatial integral of $f(|y|^2)$ is $\pi M$ by slicing.
For each $p_e$ integrate the local inequality in $dy$ at centers
$|y-p_e|=s\ge R$ against the density
$$
 g(s)=\frac{Q}{\pi M}(s^{-6}+6\ell s^{-7}).
$$
Ignoring any deduction for endpoints here, its cost per endpoint is
$4Q/(3MR^3)+6\ell Q/(MR^4)$ by radial integration.

The resulting weight of an external particle at distance $r\ge1$
from this endpoint is
$$
 C(r)=\frac{\pi}{r}\int_R^\infty s\,g(s)H(s-r)\,ds .
$$
Indeed the polar angle integral changes variable to squared distance
from the external point, with upper endpoint $(s+r)^2>1/2$.
For any $1\le r_0\le r\le r_1$, put
$$
 A=\int_{R-r_0}^\infty H(t)\,dt,\qquad
 D=\int_{R-r_0}^\infty t H(t)\,dt,\qquad
 T=(r_1+D/A)^{-1}.
$$
Then
$$
 C(r)\ \ge\ \frac{Q A}{M r_1}T^5(1+6\ell T)
$$
(take zero if $A=0$). To see this use $t=s-r$, discard the range
below $R-r_0$, increase $r$ to $r_1$ in all remaining denominators,
then apply Jensen to the convex powers $-5,-6$ under density $H/A$
on that restricted interval. $D\ge0$ by symmetry of $H$.
For $r\ge13/4>R+1/\sqrt2$ take $r_0=r_1=r$; then $A=M,D=0$.
This gives $C(r)\ge Qr^{-6}+6\ell Qr^{-7}\ge F_e(x;Q)$ by
$|\xi_e|\le r$ and $12\ell/r<1$.

## Finite target

It suffices to check the total cost per endpoint is below $B(Q)$ and
$$
 \sum_{e=\pm1}(F_e(x;Q)-C(r_e))
 \ \le\ \sum_{(h,a,w)} w(K_{h,a}(x)+K_{h,-a}(x))
$$
whenever $r_+,r_-\ge1$. Outside the two balls of radius $13/4$ this
is automatic. The [checker](arithmetic.md) proves the rest. Summing
over particles and applying the integrated local inequalities yields
the strict upper bound in the reduction.
