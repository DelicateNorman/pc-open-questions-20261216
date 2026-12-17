# Does the uniqueness threshold move for quantum messages?

[Problem and sources](statement.md) · [Research excerpts](trace.jsonl)

We ask for uniqueness of the finite-graph, normalized PEPS norm-message equations. The parameter is the condition number of the positive **Gram matrix**, the square of the singular-value ratio of the injective tensor. The fixed basis and the paired bond convention are part of the problem. There is no assertion here that BP gives the exact contraction.

## What the arguments cover

* [Maximum projective distance](projective.md): contraction below 4.096679819… at degree four, and below 5 at degree three; strict distance decrease and global convergence also at the respective endpoints. The algebraic number in the notes specifies the former endpoint exactly.
* [A four-variable inequality](covariance.md) for a bounded tilt of a product distribution, using an exact finite computation.
* [Linearization](jacobian.md): the covariance bound proves uniqueness below five for product-basis diagonal tensors and for bounded reweightings of products of local measurements. The calculation also gives a sufficient test for general matrices. We have not proved it there.
* [Failure above five](bifurcation.md): two-dimensional bonds already suffice. A graph with two distinct fixed points **below** five would settle the question negatively. One unstable iteration or one locally expanding vertex would not.

These results are offered for independent review. Global convergence and uniqueness are different assertions.

## Reproducing the checks

Run from this directory. Tested with Python 3.12, python-flint 0.9.0, NumPy 2.5.5, SymPy 1.14.0 and SciPy 1.18.1.

```text
python3 -B threshold.py
python3 -B verify.py
python3 -B replay.py
python3 -B controls.py
python3 -B probe.py
```

The threshold program checks the scalar identities and root counts. The main verifier checks all 16, 256 and 65,536 endpoint tables via their orbits and certifies the sign of each determinant over the whole positive orthant. The replay program cross-checks orbit coverage and all determinant coefficients via 968,006 exact grid evaluations, then exercises sign and corner controls. The two programs share the polynomial routine being tested. The separate raw-moment computation in the replay does not use its derivatives.

The controls exercise the counterexample checker below, including the valid pair of fixed points with excessive Gram ratio. They check the transpose convention with 17 matrix units, including off-diagonal imaginary entries in the data.

The probe is exploratory. On four binary legs it perturbs a rank-two projector onto the constant strings by complex Gaussian matrices before orthonormalization, adding 3.99 times the new projector to identity. It uses 80 sets of perturbed incoming states at each of four scales. It compares a finite-difference update across a bond with the local linearization and compares the quadratic forms on the two sides. The inputs need not solve a fixed-point equation; the opposite marginal for this local test is constructed using the paired incoming and outgoing matrices. In the seeded run the largest discrepancy was below 8e-10 and no sampled local absolute eigenvalue reached one. This is not a proof or a search over all graphs.

## Exact counterexample format

Run `python3 -B candidate.py witness.json`. Only the standard library and SymPy are required. Entries may be integers, quoted rational numbers, or two-element arrays of those real scalars for the real and imaginary parts. Matrices are arrays of rows. The object has exactly these fields:

* `edges`: a list of triples [u, v, D] with integer vertices 0 ≤ u < v and integer dimension D ≥ 2. No repeated edges.
* `sites`: in vertex order starting at zero, one object with fields `G` and `lower` per site. In the Gram matrix G put the legs in increasing neighbor order; the last leg varies fastest. Supply a positive rational scale a such that both G − a I and 5a I − G are positive definite. This is possible exactly when the Gram ratio is strictly below five. Isolated vertices are omitted.
* `solutions`: two assignments. Each is a list in edge order of pairs of matrices, first the message from u to v and then that from v to u. They must have trace one. Positive definiteness is checked by exact Schur complements; this loses no singular fixed points since a positive definite Gram sends trace-one PSD inputs to a positive definite output.

The program checks exact data, not a floating-point tolerance. It is meant for small witnesses. A diagnostic failure is not a proof of uniqueness. The helper `k4()` in controls.py constructs a record illustrating the schema, with an intentional failure of the strict upper bound.
