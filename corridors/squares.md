# From one square to an arbitrary partition

This adapts the stationary coupling and patching argument of Köppl and
Steenbeck [1, §§3–4] to variable square sizes. References are in
[the question](statement.md). Fix a sufficiently large finite $\beta$.
Use [1, Lemma 4.1(a),(b)], from [2, Lemmas 3.3 and 3.5], and the
polynomial plus-boundary mixing bound [3, Theorem 1.1].
Take an integer $K>C_\beta+2$, $K\ge4$, where $n^{C_\beta}$ is the
latter mixing bound for an $n$ by $n$ square. Put $T(L)=L^K$.
Use a common rate-one graphical construction (same clocks and uniforms
for all initial states), monotone in the initial state and boundary.

**Claim.** Fix any realization of [the tiles](tiles.md), independent
of the clocks and a stationary plus process $\eta$. Start a lower
process from $\eta(0)$ with every retained square overwritten by
minus. At time $T(L)$ it agrees with $\eta$ on any prescribed box of
side at most $L^b$, except with probability smaller than any inverse
power of $L$, for any fixed $b$. Bounds are uniform in the partition
and box location. In particular an initial state plus on $G_L$ and
arbitrary elsewhere gives a process at least $\eta$ there at that time
with the same error. All statements have a spin-reversed counterpart.

## One square

Write $B$ for a retained square from a tile of side $n\ge\sqrt L$,
$w=k\lceil\sqrt n\rceil$ with $k=\log_2 L$, $B'=B^{+w}$ and
$B''=B^{+3w}$. Couple $\eta$ to a process $\xi$ from the stationary
sample overwritten by minus only on $B$. Sandwich both between two
stationary auxiliary chains, one frozen minus on $B$ (plus phase
conditioned to be minus there), the other frozen plus off $B''$ (finite
plus-boundary Gibbs law). The ordered initial coupling exists by Gibbs
monotonicity as in [1, §4.1]; the lower initial state is also below the
overwritten one. The sandwich persists by attractiveness.

At any fixed time, at each exterior nearest neighbor of $B'$ the
disagreement probability of the two extremes equals their one-site
probability difference. Insert the infinite plus marginal between them.
The estimates cited above bound this by
$$
 C n^C(\exp(-c w^2/n)+\exp(-c n)+\exp(-c w)).
$$
Indeed the site is outside the enlargement of $B$ by $w$ (side
increment $2w$), and inside the shrinkage of $B''$ by $2w-1$
(side decrement $4w-2$). The restriction that the increment be at
most one hundredth of the inner side holds uniformly for all sufficiently
large $L$, since $w/n=O(kL^{-1/4})$.
After summing over the boundary, multiply by at most $1+C n T(L)$
to bound any disagreement there during the time interval. As in [1,
(4.6)], either disagreement persists at the final time or a boundary
clock rings with disagreement just before it. Use the compensator
of the rate-one clocks on that predictable event. The bound is still
smaller than every inverse power of $L$ since $w^2/n\ge k^2$.

On agreement of the auxiliary chains on this boundary throughout,
$\eta$ and $\xi$ coincide outside $B'$ throughout by the common updates.
Inside $B'$ both are bounded between the two chains run on $B''$
with plus exterior, from constant minus and plus interiors respectively:
on the boundary of $B'$ the stationary upper auxiliary chain agrees
with both processes and is itself between the two finite chains.
Now the latter chains coalesce on $B'$ at the final time with failure
probability at most
$$
 2 |B'|\, 2^{-\lfloor T(L)/L^{C_\beta}\rfloor}.
$$
In fact $B''$ has side at most $L$; at each site use order and the
two total variation distances to equilibrium, with submultiplicativity
of the maximal pairwise distance as in [1, (4.1)]. Thus for the two
original processes, confinement through $T(L)$ and final agreement
fail with superpolynomially small probability. This is a statement of
their own joint law, so we can now use the same $\eta$ and clocks for
all single-square comparisons; no simultaneous choice of ordered
stationary auxiliary chains is required.

## Many squares and finite influence

To determine spins in a finite set $D$ after time $t$, with failure
probability at most $2|D|e^{-b}$ one may ignore initial differences at
distance greater than $b$, for integer $b\ge4e^2 t$.
Indeed a backward sequence of $j>b$ ordered updates along a path from
$D$ has union bound $|D|4^j t^j/j!\le |D|e^{-j}$, including paths
revisiting a site, by the Poisson factorial moments. This also suffices
for comparison when the initial ordering holds only on $D^{+b}$.

Keep just the squares that meet the target box enlarged by
$\lceil4e^2 T(L)\rceil$. There are at most polynomially many by
disjointness. Use a union bound on their single-square events. On
success paste each $\xi$ on its own $B'$ and use $\eta$ elsewhere.
Every update neighborhood meets at most one $B'$ by the separations.
If it meets one, that whole neighborhood agrees with the corresponding
single-square process immediately before the ring. Thus the pasted
path is precisely the process with all the kept squares overwritten;
it agrees with $\eta$ at the final time. The influence estimate removes
the truncation, proving the claim.
