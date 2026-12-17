# Strictly uniform fields in the XY gauge glass

[Statement and sources](statement.md). The proposed extension is due to Okuyama, Ohzeki and Nishimori. The notes below give partial results for review, not a proof at all fixed fields in dimensions three and four.

1. [Gauge reduction and theorem](reduction.md). A site-dependent rotation gives independent uniform directions of fixed magnitude, with no radial noise.
2. [Angular derivative, twist and thermal second moment](torque.md). The proof adapts the spin twist from [1,3] to a probe of the transverse spin.
3. [Dimension four](four.md). A bound on the odd part of the conditional log partition function forces variance loss down a tree of boxes.
4. [Reflected harmonic](harmonic.md). Two disk integrations reduce a pair of angular Fourier coefficients to a bounded fifth cumulant. This step controls the full overlap in the ordered weak-field limit.
5. [Dimensions one and two](low.md). Standard complex translation [5] for the zero-field correlations suffices here.

The transverse estimate has explicit finite-volume bounds in the notes but the resulting constants, especially in dimension four, are not intended for practical simulation sizes. The argument uses finite positive inverse temperature and does not require any claim about behavior at zero temperature or the existence of a glass phase.

## Reproduce the diagnostics

Run in this directory with Python 3.12.3 and assertions enabled:

~~~sh
python verify.py
python -m pip install numpy==2.5.5
python angular.py
python probe.py
~~~

* [Exact checks](verify.py) enumerate the 52 partitions of five positions, check the surviving cumulant terms, polynomial disk moments and exponential bounds, then perform the projection on all 65,536 points of a finite product space. Two incorrect projections must fail.
* [Angular checks](angular.py) test the rotations and reflections and compare direct integration over pairs of circles with disk quadrature. The mixed derivatives are calculated by dividing Taylor series of the numerator and denominator on an interacting finite spin law. Reversing the order of averaging and Gibbs normalization gives an incorrect result.
* [Probe check](probe.py) uses periodic quadrature for a frustrated three-site ring, averaging the field angle at one site. It checks both signs of the probe and detects omission of the derivative of the projection.

The last two scripts use floating point. None of these finite checks establishes thermodynamic decay. See the proofs for the limiting argument.

## Status check

On 17 December 2026 UTC we checked the current arXiv PDFs against [1,3,4], the versioned Zenodo PDF and metadata for [2], and searched arXiv, OpenAlex, Crossref, Zenodo, DataCite, GitHub, Hexagon and the Commons records. Both [2] and [4] specifically distinguish the strictly uniform case. We found no resolution of the full assertion. See [selected research excerpts](trace.jsonl).
