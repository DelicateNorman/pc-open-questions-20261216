# Proof of the counterexample checker

The entry point is [verify.py](verify.py). An accepting input would
disprove the conjecture; we have **no** such input. Output after a
timeout, a partial computation or rejection is not a verdict on the
conjecture.

## Arithmetic

Write $\zeta=e^{2\pi i/2^m}$ for $3\le m\le103$ and $H=2^{m-1}$.
The input format is in [README.md](README.md). Each generator is
stored multiplied by 16. Coefficients use the integer power basis
indexed by $0,\ldots,H-1$ with $\zeta^H=-1$. This is exact since
$x^H+1$ is cyclotomic and irreducible (also by Eisenstein at two
after shifting the variable by one). Only nonzero coefficients are
stored. The Pauli basis is $X^a Z^b$, without Hermitian phase. Thus
multiplying labels $(a,b),(c,d)$ gives their sum with sign
$(-1)^{b\cdot c}$, and taking the adjoint contributes sign
$(-1)^{a\cdot b}$ and negates the root exponent.

**Ring fact.** If $\alpha\in\mathbb Z[1/2,\zeta]$ satisfies
$\alpha\bar\alpha=1$, it is a power of $\zeta$.
Indeed $1-\zeta$ is prime in $\mathbb Z[\zeta]$ since the quotient
is the field of two elements. Its odd Galois conjugates are associates
(the geometric series gives divisibility in both directions), and
their product is 2 by evaluating the cyclotomic polynomial at one.
Complex conjugation preserves this prime up to a unit.
For $\alpha=b/2^s$, $b\bar b=2^{2s}$ forces $b$ divisible by
$(1-\zeta)^{sH}$ by this prime valuation. Thus $\alpha$ lies in
$\mathbb Z[\zeta]$. All odd conjugates have modulus one since
conjugation commutes with the Galois group. Averaging their squared
moduli gives the sum of squares of the integral power-basis
coefficients, by orthogonality of the $H$ characters on the odd
powers (pairwise exponent differences have magnitude less than $H$).
It is one, so the result follows.

## Acceptance conditions

First check all eight Hermitian identities, squares equal to $256I$
in stored units, and signed commutations. By [reconstruction](compression.md)
these represent some $U$. Compute all 256 ordered products, retaining
their positive scale factors implicitly. The true products agree with
the Hermitian Pauli images up to fourth roots of unity.

For each binary Lagrangian the program takes one basis, and tests whether
all Pauli labels occurring in those four word expansions commute pairwise.
If so, the output algebra they generate lies in the span of a commuting
Pauli set (extend the isotropic span to a Lagrangian). By dimension,
this already gives a GSC pair, so **reject**. Conversely, if $U$ is
GSC this happens for its input Lagrangian. The enumeration starts with
the zero space and extends by one orthogonal vector outside the current
span, keeping each resulting space once. A whole added coset gives
the same extension and can be skipped. [independent.py](independent.py)
compares this list with reduced row echelon enumeration.

For each nonzero word $h$ the certificate provides four independent
commuting labels $b_1,\ldots,b_4$ in the original Pauli coordinates.
For each prefix ending at $j$, check that the support of
$hP_{b_j}h^\dagger$ lies in the span of that prefix. The scale of the
word cancels from support tests. Thus every prefix algebra is preserved,
since its generators land in it and conjugation is invertible.
Map the four labels to standard Zs in order by a Clifford.
The full algebra forces the word to be monomial; the shorter algebras
are exactly functions of successive prefixes of coordinate bits.
Their preservation means the permutation preserves a complete affine
flag. The true word in this frame has coefficients in the localized
ring above, hence its nonzero entries are dyadic phases. The
[finite-level bridge](bridge.md) gives $U$ at level at most $m+5$.

## Does the format miss all possible counterexamples?

No, subject to the mathematical inputs of [the reduction](compression.md).
For its reconstructed example at $m=103$ every word can be conjugated
by a Clifford to a monomial with dyadic phases on this grid and a
flag-preserving permutation. After a linear coordinate change in that
frame the flag is precisely equality of successive bit prefixes, giving
the required labels by undoing the frame. Each of the sixteen nonzero
matrix entries expands on sixteen unphased Paulis with signs and
denominator sixteen (expand the coordinate projector in the Zs, then
translate). Clifford conjugation merely permutes Paulis with fourth-root
factors. Hence a word has at most 256 terms and at most sixteen
contributions to any one Pauli label. In the generator format after
scaling by 16 each integer coefficient therefore has magnitude at most
16. The intermediate word sparsity check is valid because every
intermediate product is itself a word for a subset. This proves
existential completeness, not a practical exhaustive-search estimate.
