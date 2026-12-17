# Sufficient conditions for one incremental step

**Claim for review.** For the [stated data](statement.md), existence holds when $0\le f<\sqrt3\,a/b$. For rotationally symmetric geometry and data about the axis through the disk center normal to the face (including invariant clamp, equivariant $F,T,w$ and invariant gap), it holds for $0\le f<2S\,a/b$, with $S$ defined in [radial.md](radial.md). No bound above is claimed necessary. We use the pressure formulation of Ballard and Iurlano [1,2] and related reaction-space ideas of [4]. Here the coupling need not be compact.

## Frozen pressure and reactions

Let $K_+$ be the positive cone of $X^*$ (nonnegative on almost-everywhere nonnegative functions). The full trace on the disk has a bounded right inverse: extend by the restriction-space definition, cut off on the flat face, and use the trace lifting theorem with a further cutoff away from the clamp. The same argument applies to just the normal component, setting tangential trace to zero. The elastic form is coercive by Korn's inequality. For any $p\in K_+$ write $u(p)$ for the unique minimizer in the statement. The last term of its functional is convex by positivity, finite and norm continuous. Indeed taking a vector norm preserves the $H^{1/2}$ class and bounds its norm up to a constant by the fractional difference quotient. Continuity follows, for example, by extracting from any convergent sequence a subsequence with summable errors in $H^{1/2}$: the absolute difference quotients, divided by the square root of the Gagliardo denominator, then have an $L^2$ majorant, so dominated convergence applies. This argument applies to every subsequence. Existence and uniqueness now follow by coercivity, weak lower semicontinuity and strong convexity.

This minimizer depends strongly continuously on pressure in dual norm. On bounded pressure sets comparison with zero gives bounded minimizers. On bounded displacement sets the functionals change uniformly by at most a constant times the change in pressure norm. Comparing both minima and using the quadratic growth from coercivity gives the assertion.

By testing variations $\pm v$, the triangle inequality gives
$$
 |a_{\rm el}(u,v)-\ell(v)+\langle p,v_n\rangle|
 \le f\langle p,|v_t|\rangle.
$$
The functional on the left inside the bars therefore factors through the tangential trace as $\langle q,v_t\rangle$. Trace lifting bounds $\|q\|_{(X^2)^*}$ by a constant times $f\|p\|_{X^*}$. The zero extensions of $p,q$ are finite measures on the closed disk and $|q|\le fp$: test first on smooth fields, using positivity and the displayed inequality. This representation only requires smooth tests; general Sobolev pairings are by duality.

## Pressure approximation and a priori bound

Choose increasing finitely generated cones in $K_+$ with dense union (take a countable dense subset and successive positive spans). In the symmetric case work instead in the rotation-invariant pressure subspace and its positive cone. For a fixed cone intersected with a closed radius-$R$ ball solve
$$
 \langle r-p,g-u_n(p)\rangle\ge0
$$
for all $r$ in this intersection. This is a continuous finite-dimensional variational inequality: use Brouwer on the metric projection of $p$ minus the Riesz representative of the displayed functional onto the compact convex intersection, in the finite span.

Testing with zero yields $\langle p,g-u_n\rangle\le0$. Take a fixed lifting $h$ of $(g,w)$. Minimality along the segment to $h$ gives
$$
 a_{\rm el}(u,u-h)\le \ell(u-h)+\langle p,g-u_n\rangle-f\langle p,|u_t-w|\rangle\le\ell(u-h).
$$
This bounds $u$ independently of the cone and radius. The normal-only lifting in the frozen equation then bounds $p$ independently as well. Choose $R$ larger than this uniform bound: taking short segments to arbitrary test pressures in the cone removes the ball constraint. Testing with $0$ and $2p$ gives exact complementarity in the approximation.

## Passage to the limit

Write the resulting triples as $(p_j,q_j,u_j)$. Extract weak limits $(p,q,u)$ and subsequential limits of the three [kernel energies](energy.md). The normal trace is the trace from the fixed loads plus $W(p_j,q_j)$ by the frozen equation. Testing with each fixed pressure in the dense union gives $\langle r,g-u_n\rangle\ge0$ for the full positive cone by continuity. In the symmetric case $u_j$ is equivariant by uniqueness at fixed invariant pressure, so the limiting gap is invariant; averaging an arbitrary test pressure over rotations gives the same pairing, hence the conclusion still applies. In particular $g-u_n\ge0$ almost everywhere.

Using approximate complementarity and [the normal compliance formula](elasticity.md) with compact remainder gives
$$
 0\le\langle p,g-u_n\rangle
 =\lim_j\langle p_j-p,(u_j)_n-u_n\rangle
 =\frac{-aP_d+bM_d}{2\pi}.
$$
But $|M_d|\le fP_d/\sqrt3$, or $|M_d|\le fP_d/(2S)$ for radial pressure. In the respective strict range this forces $P_d=0$ and complementarity. Norm equivalence gives strong convergence of pressure along the subsequence. Strong continuity now identifies $u=u(p)$, as required. This argument makes no assertion at equality or for time-continuous evolution.
