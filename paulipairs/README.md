# Four-qubit Pauli images

[Question and references](statement.md) · [Selected UTC tool excerpts](trace.jsonl)

Wang and Zhang [1] posed the classification conjecture. We offer the
following conditional reduction for independent review. The key input
is their finite-level monomial structure in dimension sixteen.

1. [Finite-level bridge](bridge.md): individual conjugation frames for
   the Hermitian involutions and the role of [1, D.4 and D.14].
2. [Equations](equations.md): at most 64 phase variables and 2295 short
   non-normalization witnesses.
3. [Tangent dimension](tangent.md): the short constraints leave at most
   fifteen real directions.
4. [Compression](compression.md): valuation and parity bounds give phase
   exponent 103 and level 108. We have not enumerated this level.
5. [Certificate proof](verifier.md): algebraic checks and the relation to
   the reduction. This includes the ring argument used in compression.

## Checking a proposed disproof

Use Python 3.12 with assertions enabled. Only the standard library is
required. Run the following from this directory:

```
python verify.py candidate.json
```

Supply one JSON object with exactly three fields:

- m: integer from 3 to 103. Put H = 2^(m-1), and let zeta be the
  primitive 2^m-th root with argument 2 pi / 2^m.
- images: eight lists in order X0 through X3, then Z0 through Z3.
  A list encodes one Hermitian generator image as the sum of the
  terms c zeta^t X^a Z^b / 16. Each term is a triple of integers
  [p,t,c], with p = a + 16 b for four-bit masks a and b, least
  significant bit for qubit zero. Use 0 ≤ t < H, nonzero c of
  absolute value at most 16, no repeated (p,t), at most 256 triples
  per list. The basis is unphased, so Y = i XZ.
- flags: 255 lists of four integer labels each, in increasing order
  of nonzero word mask v from 1 through 255. Each row is an ordered
  generating basis for an invariant chain of Pauli algebras for
  the corresponding correction. Different rows may use different bases.

The program checks a single certificate, not an exhaustive search.
[reject.json](reject.json) is a deliberately **invalid** example:
T H T on the first qubit with identity spectators and standard Z flags,
where T is the pi/4 phase gate and H here denotes Hadamard. It passes
the relations and the absence of a common algebra, but fails the supplied
flag test. There is no known accepting example.

## Independent checks and negative controls

```
python bounds.py
python rank.py
python independent.py
python controls.py
```

[bounds.py](bounds.py) uses integer comparisons for the determinant and
probability estimates. [rank.py](rank.py) tests a sharpness example.
[independent.py](independent.py) checks the complete list of subspaces
by a different enumeration, and tests the Pauli arithmetic.
[controls.py](controls.py) includes diagonal gates at several conductors,
the negative control and malformed data. None of these scripts proves
the analytic reduction. The large finite checks in [1] and [2] were
not reproduced here.
