# A linear system on a torus with at most 64 coordinates

Consider a four-qubit counterexample $U$ of least level, assuming one
exists. We adapt [1, Proposition F.7] using individual involution
frames, pair constraints and short witnesses for failure. See
[the statement](statement.md) and [the bridge](bridge.md).

All the nontrivial Hermitian Pauli images $h_v$ are GSC by minimality
and are finite-level. Give each a fixed Clifford frame where it is
monomial with a flag-preserving permutation, using the bridge.
Keep those frames and permutations. For the eight generating images
$g_i$, keep the signs of fixed points and give each transposition a
variable $\theta_{ij}\in\mathbb R/\mathbb Z$ for its two phases
$\exp(\pm2\pi i\theta_{ij})$. Let $p\le64$ be the number of variables.
The original point $\theta^*$ is dyadic. At **every** point the eight
matrices are Hermitian involutions.

## Equations

Require (i) all signed Pauli commutations $g_i g_j=\pm g_j g_i$ and
(ii) that for every nonempty subset of the eight generators the
ordered product is zero off the chosen permutation in the frame
for that label sum. Product orders are fixed; the distinction
between the word and the Hermitian Pauli image is at most a fourth
root of unity, irrelevant for the zero equations. On satisfying
these conditions, every product in its frame is a unitary supported
on the indicated permutation and thus monomial.

Write $e(t)=\exp(2\pi i t)$. Each scalar equality is
$\sum_a c_a e(a\cdot\theta)=0$ with $c_a\in\mathbb Q(i)$ since
Clifford **conjugation** has this field of definition. In each
generator block a term exponent is zero or a signed coordinate
vector. A word uses a generator at most once. For each scalar
equality, combine identical exponents and partition its terms at
$\theta^*$ according to the cosets of the fourth roots of unity.

Each block sums to zero separately. Indeed in a common field $K_m$
with $m\ge3$, the powers of a primitive $2^m$-th root with exponents
$0$ through $2^{m-2}-1$ form a basis over $\mathbb Q(i)$ by the
cyclotomic degree formula. Fix a reference exponent $a_0$ in each
block and impose the equalities
$$
 (a-a_0)\cdot\theta=(a-a_0)\cdot\theta^*\pmod1 .
$$
Each right side is a quarter-integer. If a nonzero row is entirely
even, take half the row and use **its value at the original point**
as right side, now an eighth-integer. This selects a valid branch,
rather than dividing a congruence ambiguously. Drop zero rows.

Call the resulting system $A\theta=b$. It contains the original point.
Every solution, including any real torus solution, preserves (i),(ii):
each vanishing block gets one common phase. A block difference in
one generator has squared norm in $\{0,1,2,4\}$, and the possibilities
0 and 4 are precisely the even vectors. Thus every row has squared
norm at most 30: at least one block contributes at most 2 unless
the whole row is divided by two. Rows from commutation or words
of length at most two have squared norm at most 6. Call these the
short rows. We will need [a lower bound on their rank](tangent.md).

## Non-normalization witnesses

By the bridge, for each of the 2295 Lagrangians $M$ some generator
$g_i$ fails to normalize $A_M$. There are Paulis $P,Q$ in $A_M$
such that $g_i P g_i^\dagger$ fails to commute with $Q$, since the
commutant of $A_M$ is itself. Use the fixed frame of $g_i$. Both
$P$ and $Q$ are still Paulis, and all factors are monomial.
Compare the two orders of multiplication on one basis vector
witnessing the failure.

Different output positions stay different for all phases, requiring
no condition. For equal positions the two phases must remain unequal.
Each amplitude is a fourth root times one product of at most two
signed variable phases, as there is one $g_i$ and one $g_i^\dagger$.
Thus a single disequality
$$
 \lambda\cdot\theta\ne c\pmod1,\qquad
 \lambda\in\mathbb Z^p,\quad \|\lambda\|_2\le4,\quad
 c\in\tfrac14\mathbb Z/\mathbb Z
$$
suffices for that $M$. There are at most 2295 such rows. We never
need to preserve the exact support of all Pauli coefficients, only
one failure of commutation per algebra.
