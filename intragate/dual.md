# Finite strip duality and the qutrit bound

Keep the geometry of [haar.md](haar.md). The bottom has no pinned spins or input edges; the $L$ fixed top leaves have one edge each. We give explicit incidence rules to address the free sides, the corners and the missing gates on even layers.

## A binary dual graph

Make a vertex $o$ for the exterior. Maintain gap labels $g_0,\ldots,g_L$, initially all $o$, with $g_i$ between sites $i$ and $i+1$ and $g_0=g_L=o$ throughout. Sweep upward. For each gate on bond $i$ in layer $t$:

1. Each incoming wire on site $j=i,i+1$ from a previous gate gives a dual edge between $g_{j-1}$ and $g_j$. Initial product inputs give no edge.
2. The internal bridge gives a dual edge between $g_{i-1}$ and $g_{i+1}$.
3. Replace $g_i$ by a fresh vertex $(i,t)$.

Finally an output edge on site $j$ joins the last $g_{j-1}$ and $g_j$ in the dual. Gates within a layer commute in these rules. Keep parallel edges and loops. Write $c$ for the last $g_{L/2}$. Both the primal and dual have $3G$ edges for $G$ gates (two outgoing wires and one bridge per gate); the dual has $G+1$ vertices.

For fixed top signs, map each primal spin assignment to the dual edge set of disagreements. Its odd vertices are exactly the gaps with sign changes at the top, counting the change between the ends at $o$, modulo two. To see this, track a fresh gap between two outgoing wires of a gate: at birth their spins are identical. Until it is replaced, the two spins change only by traversing a wire into a neighboring gate and its bridge. These updates telescope modulo two. At replacement the two incoming wires finish at a common spin, or at the top they terminate at the two pins. Every traversed disagreement toggles the parity once at that gap. The exterior parity is forced by the even total. Thus the source set is empty for all plus, and $\{c,o\}$ for the mixed boundary in our schedule.

This map is a bijection onto all edge sets with the prescribed sources. It is injective since every internal vertex connects to a fixed output by following wires forward. The dual is connected: each new gap $(i,t)$ connects to the preceding gap at $i-1$ by the outgoing wire on site $i$ (the gap at $i-1$ just before the next layer, or the final gap if $t=T$); for $i=1$ this is $o$ even if the wire skips a layer. So the incidence matrix has binary rank $G$, e.g. by a spanning tree. The number of edge sets with the given parity is $2^{3G-G}=2^{2G}$, exactly the number of primal spin assignments.

A disagreement costs $1/D$ on any wire and $1/H$ on a bridge relative to agreement. Thus the ratio $Q_D$ is exactly the zero-field Ising correlation $\langle\sigma_c\sigma_o\rangle$ on this dual graph with **hyperbolic tangents** $w=1/D$ and $z=1/H$ on the respective edges: expand the Boltzmann factors and sum spins, keeping the parity sources in the numerator. Loops give common factors. The statements extend to the empty source set when $c=o$ in a shallower strip.

## Geometry and a cut length

Deleting $o$ leaves a subgraph of the triangular lattice on $i\equiv t\bmod 2$ with steps $(1,\pm1)$ and $(2,0)$ and their negatives. The sloping edges come from wires, the horizontal edges from bridges. Indeed each ordinary outgoing wire at $(i,t)$ borders this new gap and the neighboring gap last updated at $t-1$. If a layer is skipped the wire is at an outside site and the other gap is $o$. For a bridge the two neighboring gaps are both from $t-1$ unless exterior. Each possible non-exterior edge occurs at most once: a sloping edge is identified by its higher vertex and the chosen side, a horizontal one by its midpoint and the next layer. The top row $t=T$ has no horizontal edges.

An edge to $o$ can leave only from $i=1,2,L-2,L-1$ or the bottom row $t=1$. At the bottom the unupdated gaps have value $o$. At the sides, an outside wire touches $i=1,L-1$, a boundary bridge touches $i=2,L-2$.

For $T=2L$ the distance from $c$ to $o$ is
$$
b_L=\lfloor L/4\rfloor+1 .
$$
Indeed a path ending via the bottom costs at least $T-1$ steps. A path escaping through either side changes the horizontal coordinate by at most two per step, including the step to the boundary coordinate $0$ or $L$. For $L=4k+2$ it starts on row $T-1$ at $2k+1$, so it needs at least $k+1$ steps; it can take $k$ horizontal steps left there and the final outside wire. For $L=4k$ it starts at $2k$ on row $T$, where its first step has horizontal length one. Hence at least $k+1$ steps are necessary; it can descend left once then take $k-1$ horizontal steps and the outside wire. This also gives distance one at $L=2$ by the first case.

The same distance equals the minimum number of unit edges cutting the two banks of output leaves apart in the primal. Any mixed assignment cuts the banks and its disagreements contain a dual source-to-source path. Conversely a shortest path is realized by a mixed assignment by the bijection. A general separating cut bounds an assignment cut from above by assigning each remaining component its pin sign, choosing arbitrary signs on components without pins.

## Decay from the center

For $D=3$, $w=1/3$ and $z=7/57$. On the whole triangular lattice with these periodic weights, [Cimasoni–Duminil-Copin, Theorem 1.1 and Theorem 4.4(i)](https://arxiv.org/pdf/1209.0951v1) give exponential decay of zero-field correlations. Here is the sign check. The one-vertex torus quotient has three loops of weights $w,w,z$ with the three distinct nonzero binary winding vectors (the two sloping directions form a lattice basis and sum to the horizontal one). The empty set and the triple have trivial winding and the six remaining subsets nontrivial winding. The difference of the weight sums as in their (2) is
$$
1+w^2z-(2w+z+w^2+2wz)=16/513>0.
$$
Thus we are strictly in the disordered phase and the sign persists under small changes of the three weights. Equivalently one can slightly increase all couplings and remain subcritical, using ferromagnetic monotonicity for any smaller perturbation.

Let $G_0$ denote the finite dual without $o$. By the ferromagnetic Griffiths inequalities (adding positive couplings increases the zero-field two-point function), correlations in $G_0$ are bounded by those on the whole lattice with plus boundary condition. For each neighbor $j$ of $o$, its Euclidean distance from $c$ in these coordinates is at least $L/2-2$ by the geometry above. The corresponding correlations are bounded by $C\exp(-c_0 L)$ for some $C,c_0>0$, uniformly in $j$.

For clarity, the exterior vertex cannot simply be omitted. Pin it to plus by symmetry. Combine all edges from it to each neighbor $j$ into a nonnegative field $h_j$, put $t_j=\tanh h_j$ and let $B$ be their support. For all sufficiently large $L$, $c\notin B$. We have
$$
\langle\sigma_c\sigma_o\rangle\le \sum_{j\in B} t_j\langle\sigma_c\sigma_j\rangle_0 .
$$
In fact expanding $\prod_{j\in B}(1+t_j\sigma_j)$ in the zero-field model on $G_0$ gives a numerator indexed by odd subsets $S$ and a denominator by even subsets. For each odd $S$, with $\sigma_S=\prod_{j\in S}\sigma_j$,
$$
\langle\sigma_c\sigma_S\rangle_0
\le\sum_{j\in S}\langle\sigma_c\sigma_j\rangle_0
\langle\sigma_{S\setminus\{j\}}\rangle_0 .
$$
To verify this last inequality multiply by the squared even-subgraph sum. Pair a high-temperature edge set with sources $\{c\}\cup S$ with an even set. Their symmetric difference contains a path from $c$ to some $j\in S$. Choose it deterministically using only that difference. Transfer all edges on the path between the two sets, preserving product weight and the symmetric difference. The map is injective since the path is recoverable; the resulting source sets are $S\setminus\{j\}$ and $\{c,j\}$. This proves the inequality. Summing with weights $\prod_{j\in S}t_j$ and using nonnegativity to extend the remaining even sums to the full denominator proves the field bound.

Since the boundary support has size $O(L)$, this gives $Q_3\le C' L e^{-c_0L}$. In the other direction any normalized pure state has purity at least $3^{-L/2}$ by its Schmidt rank, also after positive reweighting. Hence $-\log Q_3=\Theta(L)$.
