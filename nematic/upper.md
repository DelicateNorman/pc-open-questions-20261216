# Upper bound including macroscopic domains

Use the notation of [the pressure theorem](pressure.md). Constants with subscript $R$ may grow arbitrarily with the **fixed** strip width. We prove the upper bound with an optional local source so that the same estimate can test the distribution of row parities. Set $\eta=0$ for the pressure theorem.

At column $x$ and row $y$, let $I_{x,y}$ indicate a dimer entering from the left. Define the staggered bit
$$
 s_{x,y}= I_{x,y}\ \mathrm{xor}\ (x\bmod 2)\ \mathrm{xor}\ (y\bmod 2).
$$
For a fixed word function $g:\{0,1\}^k\to[-1,1]$ and $R\ge k$ even, include the factor
$$
 \exp\!\left(\eta v\sum_{x,y} G_{x,y}\right),\qquad
 G_{x,y}=\left(\prod_{j=0}^{k-1}H(x,y+j)\right)
 g(s_{x,y},\ldots,s_{x,y+k-1}).
$$
Let the resulting pressure be $P_q^\eta$. In the staggered bit basis write $\widetilde K_R$ for $K_R$ with the pair term changed to interchange $01,10$ and kill $00,11$ (conjugation by flips on alternate sites). Write $V_R$ for the diagonal sum of $g$ over windows in that open chain. Put
$$
 A_R=\max\{L_R(au,c),\ \lambda_{\max}(\widetilde K_R(au,c)+2\eta V_R)\}.
$$

We will show
$$
 \limsup_{q\downarrow0} P_q^\eta/v
 \le \frac{A_R}{2R}+\frac{2c+2k|\eta|}{R}.                  \tag{1}
$$
At $\eta=0$ let $R\to\infty$ to finish the pressure theorem.

## Small components and the remaining background

Use a sufficiently large torus with $n$ divisible by $2R$. In the dual graph of the pressure proof no vertex has degree one: going around a plaquette cannot give just one label change, and a vacancy already contributes two incident sides. Every component with at most six edges contains a simple cycle. On this scale there is no winding. The cycle is the boundary of a unit square or a two-square rectangle. In the first case one or two additional edges could not make a graph of minimum degree two: there is no chord or two-step outside shortcut between distinct corners. Thus the component is just the cycle in either case.

The exterior ring of nearest and diagonal neighbors has one common label $H$ or $V$: the bonds along the ring have dual edges meeting the cycle and cannot be drawn. A one-site interior must be a vacancy, since a covered site needs a same-label partner. A two-site interior has one common nonvacancy label because the middle edge is absent, and hence is exactly one dimer transverse to the exterior. These events cost exactly $aw$ and $cv$ before the extra source. The rings may share sites, but no other event interior can touch an interior, even diagonally, since then the dual boundaries would meet.

Erase these small components by filling their interiors with the exterior label. All remaining drawn edges are exactly the original components of length at least seven; call their union the skeleton, with total length $\ell=D$. The remaining exponent of $q$ is at least $\ell$: each $HV$ edge costs one jump, and each remaining vacancy pays at least four, covering every incident edge. The counting factors for remaining vacancies and the skeleton cost at most $C^\ell$ (all four sides of each such vacancy are in the skeleton). The number of backgrounds for a fixed skeleton is at most $3^{1+\ell}$, since deleting the crossed bonds from the primal torus leaves at most $1+\ell$ connected pieces of constant label. Importantly, this does not cost a factor per site inside a large droplet.

## Cutting the background

Divide the torus into horizontal strips of $R$ rows starting at even rows. Take maximal consecutive runs of columns whose entire slice of the strip has background $H$. Each run is a rectangle, possibly cyclic. In the same way take vertical strips of $R$ columns for background $V$. The resulting rectangles are disjoint. Each missed horizontal-background site lies in a slice with a transverse change of background, charged to a skeleton edge, and similarly for vertical. Remaining vacancies are also charged. Thus at most $O(R\ell)$ sites are missed. There are $O(\ell+n/R)$ rectangles: each noncyclic run has a start witnessed by a longitudinal change, and each strip can have at most one cyclic run.

Record actual site states (vacancy or direction to partner) on the missed sites, at cost $\exp(O_R(\ell))$. For a pair event in a horizontal background, its two sites belong to the same column. If both are in rectangles but not the same rectangle, the event crosses a strip division. The analogous observation applies vertically. For pair events between a rectangle and a missed site, the missed-site record determines the partner position, which is forced in the rectangle. We may also record these positions at cost $\exp(O_R(\ell))$. Drop event weights touching missed sites for an upper bound since $aw,cv\le1$ for small $q$. Ordinary longitudinal dimers through the ends of runs need only arbitrary end masks.

Fix the positions of the pair events between distinct rectangles. There are at most $2N/R$ candidate bonds at strip divisions. Each selected bond costs $cv$ **once**, not the product of two independently summed half-weights. Its two sites are forced in the incident slices. Let $J$ be the number of selected bonds. The total number of forced sites is at most $2J+O_R(\ell)$.

## Bounding the source

In a horizontal rectangle count all $k$-windows internal to a slice, using the staggered incoming mask, initially ignoring the indicator of all horizontal labels. Every internal vacancy or pair invalidates at most $2k$ such terms, and every forced site at most $k$. Windows anchored in these rectangles that cross a strip division contribute in absolute value at most $kN/R$ in total. In vertical rectangles the source can be nonzero only if the anchor is an actual horizontal site, so only at a pair event or forced site. All missed anchors cost $O_R(\ell)$. Thus a valid upper bound keeps just the internal diagonal source in horizontal rectangles and pays

* $\exp(k|\eta|v N/R+O_R(\ell))$ globally,
* an extra $\exp(2k|\eta|v)$ per internal event, and $\exp(k|\eta|v)$ per forced site.

These bounds apply to either sign of $\eta$ and require no independence of the events.

## Slice transfer and cuts

Drop isolation restrictions inside rectangles, allowing arbitrary disjoint single vacancies and adjacent transverse pairs in a slice with the indicated product weights. Apart from the recorded forced sites every remaining site must be covered longitudinally. For each choice, incoming and outgoing bits complement off the event and forced sites, and must both be zero on them. Each such partial permutation has operator norm at most one. A deterministic matching gives just one description once the skeleton, labels, cuts and events are specified; conversely we are allowing inconsistent end masks and extra event sets only to upper bound the sum.

Use slice-dependent bit coordinates: xor with the longitudinal coordinate parity and the transverse coordinate parity, as for $s$. With no event or forced site the transfer is now identity. The single event transitions are directed bit flips on permitted input bits, reversed in the next slice. The neighboring paired flips require opposite staggered bits since the two physical incoming bits must coincide. Thus two unforced consecutive slices have product
$$
 I+v\big(\widetilde K_R(aw/v,c)+2\eta' V_R\big)+O_R(v^2)
$$
in operator norm, where $\eta'=\eta$ in horizontal rectangles and zero in vertical ones. Indeed the empty terms yield the two diagonal factors, single events contribute once for each direction over the two slices, and all remaining event terms have at least two powers of $v$ since $w\le v$. The extra cost per event from the source does not change the first-order term.

The norm of that product is bounded by $\exp(v A_R+o_R(v))$ using symmetry of the first-order term and $w/v\to u$. For a single slice, even with prescribed forced sites, it is at most $\exp(C_R v)$: the no-additional-event partial permutation has norm at most one, the source norm costs at most $\exp(O_R(v))$, and all other terms total $O_R(v)$. This includes the source cost of forced sites. Pair the slices of each run in order. Each pair containing a forced site costs at most $\exp(2C_R v)$ in place of the good pair bound. One unmatched slice per run is harmless. Summing the end masks or taking a cyclic trace costs at most $2^R$ times the product norm per run. These bounds overcount the full weight, including the sums over event types and partners.

There are at most $N/(2R)$ good pairs, and $A_R\ge0$. Thus besides the bulk factor
$$
 \exp\{N(v A_R/(2R)+o_R(v)+k|\eta|v/R)\}
$$
and overhead $\exp(O_R(n+\ell))$, we pay at most $(cv\,e^{C'_R v})^J q^\ell$. Sum over subsets of the candidate crossing bonds, giving at most $(1+cv e^{C'_R v})^{2N/R}$.

Finally, the number of connected dual edge sets of length $l$ containing a given vertex is at most $4^{2l}$ by a walk traversing their doubled edges. Summing independently over candidate components (ignoring compatibility) costs at most
$$
 \exp\!\left(N\sum_{l\ge7}(16 e^{C''_R} q)^l\right)
$$
after incorporating all $\ell$-dependent overhead. This is $\exp(O_R(N q^7))$ at fixed $R$. Winding components are included. Divide the log by $N$, take $n\to\infty$ first, then divide by $v$ and send $q$ to zero. Since $q^7=o(v)$ this gives (1), even with $k$ in place of $2k$ there. Only after these limits will we send $R\to\infty$.
