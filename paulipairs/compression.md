# Compressing dyadic solutions without losing the witnesses

**Claim.** If the four-qubit assertion in [the question](statement.md)
fails at any finite level, it fails at level **108**. This is a
conditional reduction, not a census of level 108. We follow [1,
Proposition F.7] with additional reductions, using their finite-level
normal form and Proposition D.14 as explained in [the bridge](bridge.md).

## Three determinant estimates

By [the equations](equations.md) and [the tangent bound](tangent.md)
we have a system
$$
 A\theta=b,\qquad \lambda_j\theta\ne c_j
 \quad\text{in }\mathbb R/\mathbb Z
$$
with a dyadic solution. There are $p\le64$ variables, equation right
sides in eighths, witness right sides in quarters, and at most 2295
witnesses. Let $r$ be the rank of $A$ and $t$ that of the short rows.
Then $p-15\le t\le r$. Choose a row basis starting with $t$ independent
short rows. For $j=0,1,2$ augment it by any $j$ witnesses independent
modulo the row space, so $r+j\le p$. Every maximal minor of this
basis with the extra rows has square at most
$$
 6^t 30^{r-t}16^j\le6^{49}30^{15-j}16^j
$$
by Hadamard, since $r-t\le15-j$ and $r\le64-j$. The rightmost
quantities are respectively below $2^{202},2^{200},2^{200}$, checked
by [bounds.py](bounds.py). Thus the 2-adic valuation of the gcd of
maximal nonzero minors of the full augmented matrix is at most
**100, 99, 99**, respectively. It suffices that there is one nonzero
minor on the chosen basis; the empty minor is one.

## Choice of a point

Use integer unimodular row and column operations for Smith form on
$A$, changing torus coordinates to $y$. Put
$D=\sum_{i=1}^r\nu_2(d_i)\le100$ for the nonzero Smith entries $d_i$.
Retain the original first $r$ coordinates. Since $d_i y_i$ is in
eighths and $y_i$ is dyadic, its order divides $2^{3+D}$.
The remaining coordinates $y_f$ are free. Every witness becomes
$q y_f\ne c'$ where $c'$ has order dividing $2^{3+D}$.
Constant witnesses are still true.

For nonzero $q$, put $v(q)=\nu_2(\gcd q)$, using the positive gcd
of its entries. Maximal-minor gcds are invariant under unimodular
operations (extend row operations by the identity on added rows).
In Smith coordinates a nonzero maximal minor must use the $r$
constrained columns and the $r$ nonzero equation rows. Hence for
one added row the gcd valuation is $D+v(q)\le99$. For two linearly
independent free parts $q,q'$ it is at least $D+v(q)+v(q')$,
by factoring powers of two from the final two rows of the free
minor. Consequently all rows with $v(q)\ge50$ lie on a single
rational line, since two independent ones would force valuation
at least 100. This also covers the one-dimensional free space case.

Take $N=103$ and $y_f=z/2^N$ with $z$ uniform modulo $2^N$.
If high-valuation rows exist, write their common direction as a
primitive integer vector $w$; they are nonzero integer multiples of
$w$. Condition on $wz$ odd, which has probability $1/2$. For every
such high row the order of $q y_f$ is exactly $2^{N-v(q)}$,
strictly larger than $2^{3+D}$ by $v(q)+D\le99$. Thus these
witnesses all hold. For a remaining nonconstant row, a particular
equality has probability at most $2^{v(q)-N}$ before conditioning:
one coefficient has exactly $v(q)$ factors of two. Conditioning
increases the bound by at most two. The union bound
$2\cdot2295\cdot2^{49-103}<1$ gives a simultaneous choice.
If there are no free coordinates just keep the original ones.
The inverse integer change of basis preserves the grid. Thus all
coordinates may be taken in multiples of $2^{-103}$.

## Reconstruction

The deformed Hermitian involutions satisfy exactly the generator
relations. The four Z images have a joint eigenvector. Applying X
images flips the corresponding eigenvalues independently, giving all
16 joint eigenspaces, each of dimension one. Start with a unit vector
in the all-plus space and apply ordered X products. This orthonormal
basis realizes the prescribed images by a unitary $U'$. No common
Pauli maximal abelian algebra is normalized, by the short witnesses,
so $U'$ is not GSC.

Every Pauli image is monomial in its specified Clifford frame with
the same flag-preserving permutation. Its entries there lie in
$\mathbb Z[1/2,\zeta]$, $\zeta=\exp(2\pi i/2^{103})$: conjugation by
Cliffords preserves this ring of matrices by Pauli expansion with
denominator 16. Each nonzero monomial entry has modulus one and hence
is a power of $\zeta$ by [the ring argument](verifier.md).
The [bridge](bridge.md) now puts $U'$ in level $103+5=108$.
The reverse implication is immediate.

We may also choose a scalar representative over $K_{103}$: solve
$XP_j=g_jX$ by linear elimination in this field. The complex solution
space has dimension one since the commutant of all Paulis is scalar,
so any nonzero field solution is proportional to $U'$.
