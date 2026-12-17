# A lower bound of 17/20 for every finite cluster (partial result for review)

**Theorem submitted for checking.** For the free three-dimensional model
in [the question](statement.md), every global minimizer has minimum
distance **strictly greater** than $17/20$. This uses a finite
computer-assisted inequality, with [geometric proof](packing.md),
[arithmetic details](arithmetic.md) and [reproduction steps](README.md).
It does not settle the proposed bound of one. The abstract of Lee and
Lim [3] suggested using both endpoints and a two-contact reinsertion.
Our test uses equilibrium at the endpoints, a weighted packing inequality
and an explicit exterior integral. It uses no numerical bound from [3].

## Two contacts after removal

Write $V(r)=r^{-12}-r^{-6}$, $m=2^{1/6}$ and $d$ for the smallest
distance. The minimum pair energy is $-1/4$, at $m$. For two particles
the conclusion follows at once. Suppose $N\ge3$ and $d\le17/20$.

The graph joining particles at distances at most $b=(22/5)^{1/6}$ is
connected in a minimizer. Otherwise translate a component rigidly as
a function of a three-dimensional displacement. At zero the Hessian
must be positive semidefinite, but its trace is the sum over crossing
pairs of $132r^{-14}-30r^{-8}<0$. This uses just second derivatives
at a collision-free configuration.

Remove either endpoint of a pair at distance $d$. The remaining set has
two centers closer than $2m$. Indeed if some edge survives this follows
from $b<2m$. Otherwise all remaining centers were adjacent to the
removed one, and the other endpoint and a third particle are separated
by at most $d+b<2m$ (use $b<1.3$ and $m>1.1$).

Join remaining centers with separation strictly less than $2m$ and take
a component containing an edge. Choose its extreme center along a
generic direction. On its sphere of radius $m$, the forward pole is
outside every open ball of radius $m$ about another center, whereas
some other point is strictly inside a neighbor's ball. Centers outside
the component cannot cover any point of this sphere by open balls.
By continuity along a path there is a point with distance exactly $m$
to the nearest other center, and no center closer than $m$.
Reinserting there costs at most $-1/2$, since all additional interactions
are nonpositive. By global minimality the sum of incident energies at
**each** original endpoint was therefore at most $-1/2$.
We do not need both removals at once.

## Incorporating the force

Rescale lengths by $d$ so the configuration is one-separated, and
multiply energies by $d^{12}$. Set
$$
 q=d^6,\qquad Q=(17/20)^6,\qquad u_q(r)=r^{-12}-q r^{-6}.
$$
Use endpoints $p_e=(0,0,e/2)$ with $e=\pm1$. For an external particle
$x$ with axial coordinate $z$, set $r_e=|x-p_e|$ and
$\xi_e=ez-1/2$. Moving $p_e$ alone outwards at speed one, the derivative
of this external interaction is $\xi_e(12 r_e^{-14}-6q r_e^{-8})$.
The mutual pair contributes $-12+6q$, so the external derivatives sum
to $12-6q$ at each endpoint. Scaling is fixed during differentiation.

Fix a scalar $0<\ell<1/6$. Define
$$
 F_e(x;q)=q r_e^{-6}-r_e^{-12}
    +\ell\,\xi_e(12r_e^{-14}-6q r_e^{-8}),\qquad
 B(q)=1-q+q^2/2+\ell(12-6q).
$$
The removal bound and the stationary derivative give
$\sum_x F_e(x;q)\ge B(q)$ over all external particles.
For $r_e\ge1$, $|\xi_e|\le r_e$ implies
$\partial_q F_e=r_e^{-6}(1-6\ell\xi_e/r_e^2)>0$,
while $B'(q)<0$ up to $Q$. Hence
$$
 \sum_x\sum_{e=\pm1} F_e(x;Q)\ \ge\ 2 B(Q).
$$
The direction of this monotonicity is essential: the certificate at
one threshold rules out **every** smaller closest distance.

The [packing majorant](packing.md) bounds the left side above by twice
a cost strictly smaller than $B(Q)$ using
$\ell=4979855424/2^{36}$ and [161 ring pairs](rings.txt).
This is the contradiction. Neither the number of external particles
nor a bound on their diameter enters the certificate.
