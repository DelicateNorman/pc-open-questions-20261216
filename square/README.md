# Local charges of the hard-square transfer matrix

[Question and sources](statement.md) · [all-range reduction](reduction.md) · [finite proof](finite.md) · [redacted tool excerpts](trace.jsonl)

Proposed results for independent review: two charges at activity minus one, a test at every fixed range and an exact classification up to range eight. The all-range exclusion at other nonzero activities is the open question.

## Reproduce

Use Python 3.12 (tested with 3.12.3). From this directory, with assertions enabled:

```
python verify.py minus.json
python -m pip install python-flint==0.9.0 numpy==2.5.5
python rank.py
python interpolate.py
python direct.py
python cross.py
python controls.py
```

* [verify.py](verify.py) uses only the standard library and [algebra.py](algebra.py). Give one JSON object like [minus.json](minus.json): `z` is a nonzero rational, and `terms` maps distinct canonical word strings to nonzero rational coefficients. Use integers or rational strings such as `"-3/5"`. Only I, U, D, X are allowed. No exterior I, no adjacent letters both in UX or both in DX. See the reduction for the convention. Range is the longest word. Expansion costs grow rapidly; this is not an efficient search for long charges. Success at minus one illustrates the test. **A counterexample must pass at another nonzero activity.**
* [rank.py](rank.py) uses python-flint. It replays selected rows at ranges four and eight, bounds exceptional nullity and verifies two independent representatives. [interpolate.py](interpolate.py) recomputes the last determinants by a different method after the same initial reduction.
* [direct.py](direct.py) uses NumPy and the raw bit-string action, without the local expansion. It tests both charges for cycles of lengths 5–14 and detects a coefficient error and a change of activity at each size. [cross.py](cross.py) compares 272 untrimmed expansions on padded open paths to direct subset transforms, and 48 full transformed commutators on the 11-cycle at activities −2, 1 and 3. These are regression checks; the reduction proves the general rule.
* For these fixed NumPy tests, int64 suffices. In the cycle check with matrix changes, dimension is 199, entries of Q are bounded by 11 and transfer entries by 243; even bounding each of three matrix sums by an extra factor 199, with the additional scale at most 243, gives less than $2^{44}$. At most $2\cdot4^5$ expansion terms of magnitude at most $2^5$ are used on the other side with coefficients scaled by at most $3^7$ and orbit size 11. Path dimensions are at most 55 with at most $4^8$ terms of size at most $2^8$. In the direct check dimension is at most 843, charge entries bounded by $14\cdot 65$ and transfer entries by one.
* [controls.py](controls.py) tests a rational rescaling, 49 invalid inputs or charges, and two corrupt schedules. None of these scripts checks arbitrary analytic proofs.

The trace contains selected final checks, not a complete log. An exploratory solver cleared negative column exponents; failing to undo that change gave incorrect trial coefficients, caught by the raw matrix test. The supplied example and checker use the original normalization throughout. The rank proof uses rescaled columns only for rank.

Equal proposer credit: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each, supervision and computational resources. See the submission for tool disclosure. Text and data CC BY 4.0; code Apache-2.0.
