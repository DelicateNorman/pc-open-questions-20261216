# Reproducing the constants and checking signs

These checks refer to the [problem](statement.md) with $J_d=2^{-d}$. They do not extrapolate from numerically reachable sizes to the iterated-logarithm limit.

## Enclosing the energy per site

Write $V=P\otimes X+X\otimes P$. For $b\ge2$ define a sliding-window operator
$$
 K_b=\sum_{0\le i<j<b}\frac{2^{-(j-i)}}{b-(j-i)} V_{ij}.
$$
Summing its translates recovers each bond of distance $d<b$ exactly $b-d$ times with the indicated compensating divisor. More precisely, in an interval of length $M\ge b$, use the $M-b+1$ complete windows. Only bonds within distance $b$ of the ends may be undercounted, with total norm error bounded in $M$ at fixed $b$. Using $\|V\|=\sqrt2$ on the remaining tail and passing to the limit,
$$
 E\le\|K_b\|+\sqrt2\,2^{1-b}.
$$
The checker takes a strictly positive vector $u$ indexed by nonempty bit sets (site $i$ is bit $i$). The vacuum decouples. Conjugation by the diagonal matrix of $u$ bounds the spectral radius on the rest by the largest row ratio $(K_bu)_s/u_s$, since all entries are nonnegative. Symmetry identifies spectral radius with norm. The verifier checks the sign before squaring the radical comparison.

For the lower bound repeat a real nonzero $b$-site vector $v$ on disjoint blocks, normalizing each. Denote by $p_i,x_i$ its normalized expectations of $P_i,X_i$. The energy density is at least
$$
 \frac1b\left(\frac{v^\mathsf T H_{[0,b-1]}v}{v^\mathsf T v}
 +\sum_{i,j=0}^{b-1} \frac{2^{i-j}}{2^b-1}(p_i x_j+x_i p_j)\right).
$$
Indeed for a block displacement $r\ge1$ the bond weight from $i$ to $j$ is $2^{-rb-j+i}$. Sum over blocks to the right only. This geometric sum is absolutely convergent, so the same expression is obtained as the large-interval limit with open ends. Both tests are rational for integer data apart from the known square root. They give
$$
 1307/1000<E<131/100
$$
from [energy.json](energy.json). The [independent check](tensor.py) uses two-site matrix actions, a slightly larger tail bound with $99/70>\sqrt2$, and reduced states of the nonnegative trial vector. Keeping only immediately neighboring blocks does **not** clear the lower endpoint (about 1.306883); keeping the next neighbors too does (about 1.307135). All farther contributions are nonnegative for this vector.

## Infinite-volume trace moments

In commutators on the full line we may group the single-site terms exactly:
$$
 H=\sum_i X_i-\tfrac12\sum_{i\ne j}2^{-|i-j|}Z_i X_j,\qquad Z=I-2P.
$$
This is notation for the interaction, not a bounded infinite Hamiltonian. Each field coefficient is $\frac12\sum_{j\ne i}2^{-|i-j|}=1$; finite open chains do not have these coefficients at their boundaries. The fixed-order absolutely convergent expansion in [moments.md](moments.md) justifies regrouping (also after expanding $P$ by the same summability estimate). With normalized trace, $[H,\cdot]$ is self-adjoint on the space of operators in finite volume. Hence the squared norm at order $N$ is the return coefficient of $X_0$ after $2N$ commutators in the Pauli basis.

Each nonzero commutator with a Pauli field preserves the set of nonidentity factors. A directed pair term anticommutes at exactly one end, so it adds or removes one site at the other end. A return path of length $2N$ therefore visits at most $N+1$ distinct sites and uses a connected set of bonds if more than one site occurs.

[loops.py](loops.py) labels sites by order of discovery and applies $[H,\cdot]/\mathrm i$, restoring $(-1)^N$ at the end. For a fixed spatial order of the labels, put $w_j$ equal to the number of bonds, with repetitions, crossing the $j$-th gap. Connectivity gives $w_j\ge1$. Summing over positive integer gaps with the origin fixed gives the exact embedding weight
$$
 \prod_j\sum_{g\ge1}2^{-gw_j}=\prod_j(2^{w_j}-1)^{-1}.
$$
This counts both orientations; an embedding and a return path determine their labels uniquely. We obtain

| $N$ | $\mu_{2N}$ |
|---:|---:|
| 1 | $2/3$ |
| 2 | $196/45$ |
| 3 | $6406588/165375$ |
| 4 | $3058250997604/6304039875$ |

For example, the first moment in the table is twice $\sum_{d\ge1}4^{-d}$.

[interpolate.py](interpolate.py) checks the first three rows by integer matrices. On $k$ ordered sites, replace $2^{-g_j}$ by an indeterminate $t_j$, so a crossing contributes a power of each gap variable traversed. Compute the squared normalized Hilbert–Schmidt norm via the squared entries of the real commutator matrix, summing over possible positions of the root. The code uses $2H$ and divides by $2^{2N+k}$ to undo this scaling and normalize the trace. Inclusion-exclusion over subsets of enabled sites, with the root among them, selects paths visiting every site. Unused sites are spectators. Each gap then has power between 1 and $2N$. For each variable use evaluation weights on $1,\ldots,2N$ sending the monomial $t^j$ to $1/(2^j-1)$ on this range, determined by a nonsingular Vandermonde system.

[square.py](square.py) checks the fourth row by keeping the polynomial matrix coefficients indexed by visited set and gap powers. For the squared Frobenius norm take inner products of coefficients whose two visited sets together cover all $k$ sites. Sum the geometric series on the resulting powers. The arrays here are signed 64-bit integers: the sum of term norms of the formal $2H$ at unit weights is at most $k(k+1)$ by triangle inequality. Thus each coefficient entry at step $j$ is bounded by $(2k(k+1))^j$ even with absolute path bounds, since the terms are sums of signed permutations. A partial inner product has magnitude bounded by $2^k(2k(k+1))^{2N}<2^{63}$ for $k\le5$, $N\le4$. Subsequent sums and fractions use Python integers.

## Why the upper constant is not immediate

For a finite interval with at least two sites, the bit-parity matrix $Q=\prod_i Z_i$ anticommutes with $H$. A real unit top eigenvector $v$ pairs with a bottom eigenvector $Qv$. But $v^\mathsf T X_0 Q v=0$ because $X_0 Q$ is skew-symmetric. An estimate from just these two extreme energies misses a selection rule. This does not preclude contributions from other near-edge states.

Also the positive Pauli-path strategy of [5] does not carry over directly. On three sites start with $XII$. The two sequences of commutators with the following signed Pauli terms, applied in the order listed, give opposite nonzero multiples of $YZX$:
$$
 (-ZIX,\ XII,\ -XZI),\qquad
 (-ZXI,\ -IZX,\ IXI).
$$
Their omitted positive weights need not match. Relative signs between paths with the same endpoints are invariant under individual Pauli basis rephasings. [tensor.py](tensor.py) verifies the sign obstruction by matrix multiplication. These obstructions do not determine the prefactor.
