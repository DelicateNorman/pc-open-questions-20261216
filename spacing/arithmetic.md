# Why the executable checks suffice

Read [the analytic target](packing.md) first. The trusted inputs are the
two checker sources and their stated toolchain. The text certificate is
checked, not trusted. Use [verify.py](verify.py) as the entry point:
the C++ half alone neither computes the budget nor validates the provenance
of the auxiliary tables.

## Scales and total cost

Let $U=2^{20}$, $P=2^{36}$. The first line in [rings.txt](rings.txt)
must encode $17/20,5/2$ in ten-thousandths and $\ell$ in units of $1/P$.
The remaining lines encode $h,a$ in units of $1/U$ and positive weights
in units of $1/P$. [verify.py](verify.py) uses rational arithmetic for
the ring costs and 144-bit Arb balls for the mass and total cost. It
requires a strictly positive lower bound on the slack. The supplied
certificate has slack greater than 0.01655 per endpoint.

## Meridian

By rotation and reflection we need only positions $(s,0,z)$ with
$s,z\ge0$. The nearer endpoint is at height $1/2$.
If either $s$ or $z$ exceeds four, both endpoints satisfy the exterior
test. [cover.cpp](cover.cpp) covers the closed square $[0,4]^2$ by
recursive quartering, retaining boundaries. A box is discarded if
the largest possible squared distance to the nearer endpoint is below
one, or the smallest is at least $(13/4)^2$. Otherwise clamp each
lower squared distance to one. The bounds for a squared coordinate
use both endpoints and, for the minimum, zero if the range straddles it.
Every nondiscarded box must satisfy the majorization inequality or
split into four. An unresolved square at side $1/U$ fails the check.

In function 'site', for one endpoint let $x=r_e^{-2}$.
With lower and upper bounds $a,b$ for $x$, the energy part is at most
$Q b^3-a^6$ and the factor multiplying $\ell\xi_e$ lies between
$12a^7-6Q b^4$ and $12b^7-6Q a^4$. Use all four signed products
with the endpoints of the range of $\xi_e$. Subtract the lower bound
on $C$ below. Alternatively if the entire radial interval is exterior,
return zero for this endpoint, since $F_e-C\le0$.

## Tail tables

Take $r_0$ by rounding the minimum distance down to a multiple of
$1/4096$ and $r_1$ by rounding the maximum distance strictly up in
units $1/U$. For each pair $(w,c)$ in $H$ clamp $R-r_0$ to
$[-\sqrt c,\sqrt c]$, calling the result $v$. Integration gives
contributions to $A,D$ respectively
$$
 w\left(\frac8{15}c^{5/2}-c^2v+\frac23cv^3-\frac15 v^5\right),
 \qquad w(c-v^2)^3/6 .
$$
Arb certifies a lower bound on $A/M$ and upper bound on $D/A$ in
units $1/P$. For a vanishing or unresolved small cap use the trivial
zero lower bound for its whole contribution. The program evaluates the
Jensen expression by rounding down all positive multiplications and
divisions after increasing the denominator in $T$.

## Azimuthal averages

With ring height $a$ (either sign), squared distance to a ring point is
$v+b(1-\cos\theta)$ where $v=(s-h)^2+(z-a)^2$ and $b=2sh$.
Use separate maxima for $v$ and $b$ on the box: since $f$ is
nonincreasing this gives a lower bound on the average. A ring with
minimum $v\ge1/2$ contributes zero everywhere on this box and its
descendants. Other rings are nonnegative so one may stop as soon
as the sum suffices.

For each hinge put $m=c-v$. Its positive-part average is
$$
 \frac1\pi\int_0^\pi(m-b+b\cos\theta)_+\,d\theta
 =\max_{0\le y\le1}\left((m-b)y+\frac b\pi\sin(\pi y)\right)
$$
since the integrand before truncation is decreasing. The answer is zero
for $m\le0$, and $m-b$ for $m\ge2b$. Otherwise sample this concave
function at $y=j/N$, $N=2048$, using a certified floor of
$P\sin(\pi j/N)/\pi$ from Arb (the endpoints are zero).
The integer sequence of floors is checked to have nonincreasing
differences, so binary search finds the exact maximum of the rounded
samples. This is a lower bound. For an upper bound add
$b(1/P+1/(2N^2))$: flooring loses at most $b/P$ and linear interpolation
on a mesh interval costs at most $\pi b/(8N^2)$ by the second derivative.
Use lower bounds for the two positive hinges and an upper bound for
the negative hinge, combine with coefficients $2,2,-4$, and clamp
below at zero. The common denominator $12 U^2$ makes all three
thresholds exact.

## Integer audit

The quantity and coordinate scales above are separate. Products of
quantities are divided by $P$ with floor or ceiling for nonnegative
operands. The final signed force multiplication truncates toward
zero then adds one unit for an upper bound. Integer square root
uses a floating estimate but corrects it in both directions by
integer comparisons. The candidate list is restricted to at most
256 rows, $0\le h,a\le4$ and weights at most one before reflection.

Coordinates and differences have magnitude at most $8U$, and
$12v$ in coordinate square units is at most $12\cdot128U^2$.
The signed product with an axial coordinate is bounded by
$4.5U\cdot 13P<2^{63}$ since $0\le a,b\le1$ in the reciprocal
bounds, $Q<0.38$ and the force factor is in $[-3,12]$ up to rounding.
The accumulated weights fit even at $512\cdot 2P$. Larger intermediate
products (angle scaling, powers, ratios and signed multiplication by
the force multiplier) use signed 128-bit arithmetic; even the largest
distance-scale product times $P$ is below $2^{90}$. The build requests
signed overflow traps. An interrupted or incomplete run is not acceptance.
