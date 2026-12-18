# A long belt with smooth ends

Take lengths $W,R,D>0$ with $W/R$ small and $D>4R$. We construct a simply connected region of area $DW+O(R^2)$, perimeter $\ell=2D+O(R)$, with straight sides over $0\le x\le D$ at $y=\pm W/2$. The two tips flare out on length scale $R$. We record explicit, nonoptimized estimates to avoid a uniformity assumption on curve families.

## Template

Put $h(t)=3t^2-2t^3$, $0\le t\le1$, and
$$
 H=\tfrac12\int_0^1\sin(\pi h(t))\,dt.
$$
Then $1/16<H\le1/2$ by the middle half of the integral ($h(1/4)=5/32$). The left cap starts at $(-R,HR)$ and follows the unit tangent
$(-\cos(\pi h(t)),-\sin(\pi h(t)))$ at arclength $Rt$. It ends at $(-R,-HR)$ by reflection. The cap lies to the left of $x=-R$. For $x\in[-R,0]$ join it to the two long sides by the graphs
$$
 y=\pm\left[ W/2+(HR-W/2)b((x+R)/R)\right],\quad
 b(t)=1-10t^3+15t^4-6t^5 .
$$
Use reflection in $x=D/2$ for the right end. The resulting boundary is a simple closed curve, since the cap height is strictly monotone inside and the graphs never meet. Both the cap and the graphs have zero curvature at their joins. Tangents match; the signed curvature $\kappa$ is Lipschitz.

Assume $W/R<1/16$. The graphs have slope at most one, since $|b'|\le2$. By $|b''|\le6$, $|b'''|\le60$ and the graph curvature formula, their curvature is at most $3/R$ in modulus and its arclength derivative at most $60/R^2$ a.e. For the caps the corresponding bounds are $5/R$ and $20/R^2$ by the angle formula. Hence
$$
 \mathrm{area}\le DW+4R^2,\quad
 2D\le\ell\le 2D+10R,\quad
 \int\kappa^2 ds\le250/R,\quad
 \int|\kappa'|^2 ds\le36000/R^3 .
$$
Indeed each end lies in a $2R$ by $R$ rectangle and only the ends contribute curvature.

## A collar with two possible sheets

Orient counterclockwise, denote the arclength curve by $\Gamma$, its inward normal by $n$, and set $X(s,t)=\Gamma(s)+t n(s)$. We use $-W\le t\le W-1$ with $W>4$ and $W/R\le10^{-4}$. Its Jacobian $J=1-\kappa t$ is in $[1/2,3/2]$. Every positive displacement in this range is inside, every negative displacement outside. Multiplicity is at most two. In the double-covered part at least one of the two displacements has modulus at least $W/2$.

Here are details.

1. Two base points within $2W$ of one another on the same upper or lower graph (including the straight side) are at arclength distance at most $3W$ by the slope bound. On the same cap the corresponding distance is at most $12W$: within one parameter half the tangents lie in a quadrant, so chord is at least length divided by $\sqrt2$; across the midpoint the central interval $[1/4,3/4]$ contains at least half the subarc and the vertical tangent has magnitude at least $0.4$ there.
2. A cap point within $2W$ of a graph must be near the corresponding endpoint. Indeed on the left cap the horizontal distance from $x=-R$ is at least $R\min(t,1-t)/4$ in the **cap parameter**, by integrating the cosine on the first quarter and reflecting. Thus the point is within $8W$ in arclength of one endpoint. The other base lies within $2W$ horizontally of the join. Since the two endpoints differ in height by $2HR>R/8$ and the graph slope is at most one, the endpoints involved must agree. Again the arclength distance is at most $12W$. Opposite caps cannot come this close.
3. Normals with distinct base points within arclength $u\le12W$ cannot meet at displacements of magnitude at most $W$. Project their base chord onto the first tangent: its magnitude is at least $u\cos(5u/R)>u/2$ whereas the projected difference of the normal displacements is at most $5Wu/R$. At a single base the normal parametrization is injective.
4. Thus any two distinct sheets at one point must come from opposite graphs, whose vertical separation is at least $W$. There cannot be three sheets and the stated displacement bound follows. A positive normal segment of length less than $W$ cannot hit the boundary again. An outward normal from a graph moves away from the opposite graph vertically; from a cap any other possible intersection has already been excluded. Local sidedness therefore extends over the claimed ranges. This proves the collar assertions without assuming a globally injective normal coordinate system.
