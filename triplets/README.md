# Single-count false acceptance in triplet networks

[Question and references](statement.md). The ideal source model and graft are due to Li and Liu. We ask about a worst-case count reassignment, and offer these results for review:

* [Structural tests](tests.md), including a characterization on every two-label restriction.
* [The graft obstruction](graft.md), a four-label family and counterexamples, including a double count on a retained host path.
* [Two published designs tested against the stronger condition](examples.md).
* [Finite proofs and certificate format](checks.md), [verified seed](six.json), [run excerpts](trace.jsonl).

Python 3.12, standard library, with assertions enabled. In this directory:

```sh
python3 -B verify.py six.json
python3 -B holes.py
python3 -B family.py
python3 -B graft.py
python3 -B changes.py
python3 -B controls.py
```

[Verify a small network](verify.py) or inspect the [second enumeration](holes.py), [family checks](family.py), [counterexample checks](changes.py) and [negative tests](controls.py). The [graft script](graft.py) also generates explicit designs: `python3 -B graft.py --size 85` writes a JSON network with 85 paths per group to stdout. Large instances rely on the graft theorem, outside the small checker's size range.

The four-label family grows the number of paths. It does not show unbounded local dimension.
