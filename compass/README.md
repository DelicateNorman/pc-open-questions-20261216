# Reading the direction of a three-dimensional XY magnet

[Problem and references](statement.md) · [Selected UTC tool excerpts](trace.jsonl)

The stiffness conjecture and the underlying physical question belong to Xun, Masaoka, Cao and Watanabe [1]. Here the experiment is defined by two independent selected blocks and one common uniform rotation; we do not assume uniqueness of a zero-field Gibbs state or claim a theorem on spatial clustering. The following partial results are offered for independent review.

1. [Capacity normalization](capacity.md) gives a discrete-to-continuum sandwich for every integer radius, and a random-walk bound.
2. [Explicit reader](lower.md) uses the selected-state infrared estimate [2] to get a finite-alphabet lower bound.
3. [Information upper bound](upper.md) uses the circle score and a lift to the real line. [Current correction](current.md) bounds the Fisher information without treating the XY spins as a free field.
4. [Consequences and finite example](finite.md) give the leading logarithm and a strict information separation at two temperatures. [Clamped stiffness](twist.md) gives two response formulas and an additional **conditional** route to matching the constants. The equality at fixed low temperature remains open to our knowledge.

## Reproduce

Use Python 3.12 (tested with 3.12.3), assertions on. From this directory:

```
python -m pip install python-flint==0.9.0
python verify.py example.json
python rational.py
python controls.py
python twist.py
```

[verify.py](verify.py) tests a proposed strict finite information gap in nats by the sufficient condition in [finite.md](finite.md). Use the seven fields in [example.json](example.json). Radius and extra layers must be integers. The remaining entries accept integers or quoted rational strings. The angle slack is the fractional loss allowed in the longitudinal projection; the cut width is in radians. Rejection does not rule out a true gap. No calculation of an optimal reader or of an infinite-volume spin integral is needed. The analytic inequalities and the cited infrared input require proof review.

[rational.py](rational.py) rechecks that one example independently with integers and fractions. [controls.py](controls.py) checks two comparisons, eighteen rejections and label rounding on finite grids. [twist.py](twist.py) is a separate exact finite-graph test of the response conventions. The numerical circle diagnostic in the trace is not used in a proof.

Equal proposer credit for this Commons contribution: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computational resources. Text and data CC BY 4.0; code Apache-2.0.
