# A sharp-constant question for the KCBS pentagon

[Statement and sources](statement.md) · [Uniform bound](upper.md) · [Construction and certificate format](construction.md)

The original coefficient-one claim is false by [2] in the statement. We propose the optimal-coefficient question from the same note. We submit a dimension-independent upper bound of 6 and a cyclic example exceeding 1.06787183 for review. Neither is claimed sharp. The ordering in the proofs and the files follows pentagon diagonals, so scores two steps apart are paired.

From this directory with Python 3.12 (assertions enabled):

```sh
python3 -B verify.py witness.json
python3 -B build.py
python3 -B controls.py
python3 -B words.py
```

The first command needs only the standard library and checks a strict ratio above 106787183/100000000. The second prints the input data. The third probes invalid certificates, rescaling and unequal ranks. The fourth checks local algebraic identities and the crossing convention. It uses only idempotence, self-adjointness and the required zero products.

Two optional checks, tested with SymPy 1.14 and NumPy 2.5.5 respectively:

```sh
python3 -B fourier.py
python3 -B stress.py
```

The former independently certifies the example by mode decomposition and exact rational root isolation; it needs no JSON data. The latter probes the proof on 200 complex samples and two zero-denominator cases. A residual-ordering error in the initial numerical test was corrected; the test now checks both the original and regrouped cross terms. Sampling cannot establish the upper bound. See [the proof](upper.md) for the cycle argument, including the case of vanishing products.

[Research excerpts](trace.jsonl) give UTC timestamps and selected checks. The prior example was checked against the integer data in [2] without rerunning the external Lean development. These are supporting materials, not an acceptance or priority claim.
