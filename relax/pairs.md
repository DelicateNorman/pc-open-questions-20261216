# Ordered cross edges from monotone work

Use the [preliminary facts](two.md). Write the two line measures as $m(ds),n(dt)$, and denote the one-dimensional required longitudinal forces per unit mass by $A(s),D(t)$. The transverse forces will be written using $g(s),h(t)$. All four are affine. We treat nonparallel and parallel supports separately. A quantile coupling of equal-mass positive measures here means the pair of their increasing generalized inverse distribution functions on $(0,L)$ with Lebesgue measure, where $L$ is their common mass. Thus upper tails correspond to final intervals; ties are allowed.

## Intersecting lines

Use as coordinates the two affine slacks of the supporting lines, scaled to one at the original origin. They are independent and nonnegative. The sites are $(s,0),(0,t)$ for $s,t>0$, with a possible additional mass $w$ at $(0,0)$. Write
$$
 F(s,0)=(A(s),-g(s)),\qquad F(0,t)=(-h(t),D(t)).
$$
Testing with $(0,-\phi(s))$ on the first axis and zero on the other for nonnegative Lipschitz $\phi$ vanishing near zero gives $g\ge0$ on the positive support of $m$. Indeed the assignment is monotone since the cross work is $t\phi(s)\ge0$ and all within-axis work vanishes. Interchange axes for $h\ge0$. Neither $g$ nor $h$ can vanish identically: $F$ has invertible linear part and vanishes at $(1,1)$, so no component vanishes on a line missing that point.

Torque balance gives equal masses $L$ for the measures
$$
 d\alpha=s g(s)\,dm,\qquad d\beta=t h(t)\,dn .
$$
If $L=0$, the support is finite. Otherwise take quantiles $s(z),t(z)$ of $\alpha,\beta$. At each $z$ use masses per unit $dz$ and cross conductance
$$
 m_z=1/(s g(s)),\qquad n_z=1/(t h(t)),\qquad J_z=1/(s t).
$$
These quantities are finite and positive almost everywhere; the masses integrate back to the original measures away from zeros of $g,h$. We need no integrability of $J_z$ itself. The transverse loads match exactly; subtracting the edge leaves scalar loads
$$
 R_1=A(s)m_z-1/t,\qquad R_2=D(t)n_z-1/s.
$$
They are integrable since $\int dz/t=\int h\,dn$, and similarly for $s$.

An atom at a positive zero of $g$ or $h$ keeps its longitudinal load with no cross edge. Place it at the appropriate end on its axis: nonnegativity of an affine function with one zero on the support makes that zero extremal. Give the corner the two initial loads $wF(0,0)$, one on each axis. Both total residuals are zero by force balance.

### Why the upper tails are nonnegative

For nondecreasing Lipschitz $0\le u\le1$ vanishing near zero, and $k\ge0$, use the following field on the two axes:
$$
 U(s,0)=(u(s),ksu(s)),\qquad U(0,t)=(-(kt-1)_+,0).
$$
It agrees at zero, is Lipschitz there, and is monotone: the cross work divided by $s$ is $(1-kt)u(s)+(kt-1)_+\ge0$. The work inequality is
$$
 \int A u\,dm\ \ge\ k\int u\,d\alpha-\int(k-1/t)_+\,d\beta.
$$
Approximate any open or closed upper tail of positive coordinates by such tests. At threshold zero one obtains all strictly positive coordinates by a limit. For tail mass $l$ in $\alpha$, the supremum of the right side over $k$ equals $\int_{L-l}^L dz/t(z)$. In fact $1/t$ is decreasing, and a threshold $k$ separating its smallest $l$ units of mass from the rest realizes the equality, with ties split arbitrarily. At $l=0,L$ take limits if necessary, using integrability.

Thus every full upper tail of first-axis residuals is nonnegative. A partial cut of a quantile plateau also works: $R_1$ is nondecreasing on the plateau because $s$ is constant and $t$ increases. A final portion contributes at least the proportional part of the plateau integral, so the tail is at least the interpolation of the two endpoint tails. The same holds with axes interchanged. In particular the initial corner loads are nonpositive. Within any initial or final group of extra atoms use the coordinate order on each axis separately. Taking complements proves the required nonpositive prefix conditions.

## Parallel lines

Map the lines to $(s,0)$ and $(t,1)$, ordering both by increasing first coordinate. The transformed original origin has height in $(0,1)$. Write
$$
 F(s,0)=(A(s),-g(s)),\qquad F(t,1)=(D(t),h(t)).
$$
Again $g,h$ are nonnegative on the respective supports: take $(0,-\phi(s))$ on the lower line and zero above, or $(0,\phi(t))$ on the upper line and zero below, for nonnegative Lipschitz $\phi$. Neither affine function vanishes identically: the vertical component would otherwise vanish on that line and at the off-line point $c$, contradicting invertibility.

Take the increasing coupling of $g\,dm,h\,dn$, of equal mass by vertical balance. Zero mass or an extra zero of $g$ or $h$ is handled as before; there is no corner. The pair has masses $1/g(s),1/h(t)$ per unit parameter and conductance one. The scalar residuals are
$$
 R_1=A(s)/g(s)-s+t,\qquad R_2=D(t)/h(t)-t+s .
$$
Total horizontal load and torque balance imply that each integrated residual, including unpaired atoms, is zero: the forces left are horizontal at heights zero and one.

For nondecreasing Lipschitz $0\le u\le1$ and real $k$ use
$$
 U(s,0)=(u(s),(s-k)u(s)),\qquad U(t,1)=(0,(t-k)_+).
$$
The cross work is $(k-t)u(s)+(t-k)_+\ge0$, and within-level work is nonnegative. Hence
$$
 \int (A-sg)u\,dm\ge -k\int u g\,dm-\int(t-k)_+ h\,dn .
$$
For an upper tail of $g\,dm$-mass $l$, optimize in $k$ at the matching quantile of $t$. The right side becomes $-\int_{L-l}^L t(z)\,dz$. This proves the first residual tail condition including ties as before. Reflect vertically for the other.

## Behavior at the ends

The quantile coordinates have one-sided limits at both ends. At any end with zero cumulative vector, at least one residual has fixed weak sign in a neighborhood, up to a null set. Here are the details.

* For parallel lines, if either transverse factor tends to zero, its longitudinal load has a nonzero limit (the full force does not vanish there). The corresponding residual diverges with fixed sign since the coordinates stay bounded.
* For intersecting lines with positive limiting coordinates the same argument applies. If $s$ tends to zero and $t$ has positive limit, then $A(0)\ne0$ implies $A(s)/(s g(s))$ diverges with fixed sign and $1/t$ stays bounded. If instead $A(0)=0$, the affine function $h$ has $h(0)=0$ and is not identically zero, hence $h(t)$ stays away from zero and $R_2$ tends to $-\infty$. Swap axes for $t$ alone tending to zero. If both tend to zero, $g(0),h(0)\ge0$ and they cannot both vanish since $F(0,0)\ne0$. Thus $A(0)=-h(0)$ or $D(0)=-g(0)$ is strictly negative, giving the assertion.
* In the remaining regular cases the two residuals have finite limits. If both limits were zero, the limiting pair by itself would have zero total load, so its positive two-point mass law would have barycentre $c$. At the lower end the two coordinates are minima among paired sites, and at the upper end they are maxima. **One must also account for unpaired masses**: a zero of a transverse factor can lie beyond those paired sites. In that situation, if the initial cumulative vector (or the final vector just before terminal extras) is nonzero, one coordinate is already strictly slack and the small-variation argument of [the replacement lemma](replacement.md) applies instead of a sign condition.

To make this last qualification precise, suppose the cumulative vector at the end in question is zero. If there were extra mass on that side of the interval it and its complement would both be centred. The ordered-means argument of [two.md](two.md) excludes such a split for infinite support, since both nonempty centred parts must meet both lines away from the corner. Thus there is no extra mass there. Compare the limiting pair and the whole law in the same order. In the parallel case their weighted means coincide. For intersecting lines, at the lower end there is no corner, so equality of the respective line means follows directly; at the upper end the law has smaller or equal line means than the pair and hence corner fraction at most that of the pair, which is zero. In either case equality with the respective extrema forces finite support. This excludes two zero limits whenever the cumulative vector vanishes.

Accordingly the endpoint condition used here is the slightly more general one in which either some increment has fixed sign **or** some inequality is strict at the endpoint. In the latter case choose the end interval so that the integral of the absolute increment of the strict coordinate is smaller than its endpoint slack. This works backwards at the final endpoint since the total increment of the interval is preserved.
