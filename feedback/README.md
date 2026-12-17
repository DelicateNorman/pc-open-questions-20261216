# Two teaching signals in a dense circuit

[Question and numbered references](statement.md) · [UTC tool excerpts](trace.jsonl)

We propose the complete-interior question. We use the infinitesimal
physical learning model of [1,4], the separable bootstrap of [2], and the
Lie-rank framework of [3]. The proof for ladders in [4] concerns a
different family. For example, already in a one-cell ladder with unit
conductances the upper readout voltage is 2/3, and its response to unit
current at itself with grounded inputs is 2/3. If we add an edge from
that readout to the low input, its learning derivative for this voltage
at zero new conductance is -4/9. Thus a missing edge and a trainable
edge initialized at zero do not give the same vector fields.

Partial results submitted for review:

* [Two restricted classes of integrals](rigidity.md), all sizes.
* [At least 2n-2 independent directions](limit.md), all sizes.
* [Generic rank, exact tests and proofs](certificates.md), including a
  finite symbolic cutoff at fixed size and the explanation of the
  modular witnesses. Full generic rank is certified here for 2 to 12
  free nodes. We do not know the answer for larger sizes.

## Reproduction

Python 3.12.3, NumPy 2.5.5 for the main check, also SymPy 1.14.0 for
the independent checks. Run here with assertions enabled:

```
python verify.py
python forward.py
python controls.py
python algebra.py
python scales.py
```

The main program checks [these witnesses](witnesses.json). To test your
own, run `python verify.py PATH` with a JSON list of 1 to 32 records,
for instance:

```json
[{"n":2, "p":1009, "g":[1,2,3,4,5], "minor":155}]
```

Each record has exactly those fields. Supply an integer n from 2 to 12,
a prime m < p ≤ 4093, and m positive integer conductances at most
one billion. Order: to the high input in node order, to the low input
in node order, then internal edges in lexicographic pair order.
The last field is the nonzero determinant residue between 1 and p-1,
after dropping the last column from the row matrix in
[the certificate proof](certificates.md). Rows after the first carry
the factorial divisors specified there. The grounded matrix must be
invertible modulo p. These are checker limits only.

Expected results:

* Rank 4, 8, 13, 19, 26, 34, 43, 53, 64, 76, 89 in increasing n.
  The independent forward calculation compares 25,322 entries modulo
  1009 and computes the second set of minors modulo 1013.
* 29 invalid records or duplicate fields and four symmetric points
  rejected; 40 irregular tests agree at primes 1031 and 4093.
* Direct n=2 rational minor 1174786125/45546911175541865728.
  The one-output sampled systems at n=2 through 6 leave just the
  radial direction among symmetric linear gradients and no constant
  or pure edge-square gradients.
* Rational probes for 1, 2 and 3 hidden nodes at link scales 10^-4
  and 10^-7. In original coordinates they compare the j-th bracket
  multiplied by the scale to power j with the predicted limit, for
  j=1 through twice the hidden count. Errors decrease by a factor
  between 900 and 1100. Only the printed maxima are rounded.
  These probes check the expansion; the proof uses continuity and
  does not extrapolate from these data.

A rejected input is **not** evidence of generic rank loss. A positive
finite check is **not** evidence of global controllability.
