# Two stages, then alternating scales

All references and the process are as in [the question](statement.md).

**Partial theorem for review.** At each sufficiently large fixed finite
$\beta$, take $K$ as in [the square estimate](squares.md). For any
$$
 \tfrac12<s<\tfrac12+\frac1{4K}
$$
and any prescribed positive deficiency, there is a translation-equivariant
function of independent labels with initial plus density above one minus
that deficiency and with both phases as weak subsequential limits.
Its spin at zero has radius-$r$ predictors with error $O(r^{-s})$ on
the same labels. For this law there is a sequence $r_j\to\infty$
on which every representation incurs error at least $c r_j^{-s}$; see
[the obstruction](obstruction.md). In particular the theorem does not
reach exponent one.

## Preparing only the necessary part of a grid

Write $a=2s-1\in(0,1/(2K))$, $L=2^k$ and
$$
 m=\lfloor ak\rfloor+4\lceil\log_2 k\rceil,\qquad H=2^m,
 \qquad b=\lceil4e^2 H^K\rceil .
$$
Thus $H$ is within constant factors of $L^a k^4$ and $b\le\sqrt L$
eventually. Take two independent [partitions](tiles.md) at sizes
$L,H$ with corridors $G_L,G_H$. Force the desired sign only on
$$
 M_L=G_L^{+b}\cap G_H .
$$
This is a radius-$6L$ rule. Independence and the strip estimates give
$$
 \Pr(0\in M_L)\le C\frac{k}{\sqrt L}\frac m{\sqrt H}
 \le C_s L^{-s} .
$$
The logarithms in $m$ were chosen so that $m/\sqrt H$ is comparable
to $L^{-a/2}/k$.

We show that any configuration set to plus on $M_L$ produces, after
$T(H)+T(L)$, a configuration at least a stationary plus sample on a
given fixed finite window $D$, with high probability. Use common
updates with a stationary process $\eta$ started from an independent
plus-phase sample. Put
$W=D^{+\lceil4e^2T(L)\rceil}$. At time $T(H)$ the actual process
dominates $\eta$ on $W\cap G_L$ with probability tending to one:
compare to the process initially plus on $G_H$ and minus elsewhere.
This initial comparison holds throughout $(W\cap G_L)^{+b}$, which
is enough by finite influence since $|W|$ is polynomial in $L$.
The comparison process dominates $\eta$ on $W$ at $T(H)$ except for
a superpolynomially small error in $H$, by the square estimate at
scale $H$; $W$ has polynomial side in $H$ since $a>0$.

At this intermediate time start another comparison from $\eta(T(H))$
with all retained large-scale interiors overwritten by minus. It lies
below the actual configuration on $W$ on the preceding success event.
By finite influence, comparison on $D$ survives the next $T(L)$
units with high probability. The square estimate at size $L$ makes
the last comparison process agree with $\eta$ there at the end.
Apply this estimate **unconditionally**, then union-bound the failures:
$\eta(T(H))$ has its stationary law independent of the partitions and
future clocks, whereas conditioning on earlier successes could bias it.

The actual process is bounded above by the process started all plus,
which converges locally to the plus phase. For instance this follows
by attractiveness, comparison with the stationary plus state and then
with finite plus-boundary boxes run to equilibrium before increasing
their size. On every finite window use increasing events (all-plus
requirements on subsets already determine the marginal). This gives
local convergence along the indicated times as $L$ grows. Reverse all
spins for the minus assertion.

## One law for the entire time sequence

Start with all plus. Choose an integer $k_1$ sufficiently large and
iterate $k_{i+1}=k_i^2$, writing $L_i=2^{k_i}$. In stage $i$ overwrite
the spins on $M_{L_i}$ by minus for odd $i$ and plus for even $i$,
using fresh independent labels. These are **construction stages for
the initial condition**, not interventions during the dynamics.
The probabilities are summable and their sum can be made arbitrarily
small. Thus every site stabilizes almost surely by Borel–Cantelli
and countability. On the invariant null event of a failure one can
take all plus. The resulting initial law has the required density.

For $6L_i\le r<6L_{i+1}$, stopping after stage $i$ costs at most
$\sum_{j>i} C_s L_j^{-s}\le 2 C_s L_{i+1}^{-s}=O(r^{-s})$
at any given site. Enlarge the constant for smaller radii.
This gives approximate local functions, not a certificate of exact
determination by any finite window.

At stage $i$ the truncated initial condition has the desired forced
sign, so the corresponding law at time $t_i=T(H_i)+T(L_i)$ tends
to the indicated phase along each parity. Later overwrites affect
the initial condition in $D^{+\lceil4e^2 t_i\rceil}$ with probability
at most $O_D(L_i^{2K}L_{i+1}^{-s})=o(1)$. Outside that box use
finite influence once more. This proves the subsequential limits
for the single final law.
