# When transverse dimers are no more expensive than vacancies

[Open question and sources](statement.md) · [Selected research tool outputs](trace.jsonl)

These notes address the regime left open by Qidong He in Model II of Heilmann and Lieb. They give partial results for review. The question concerns every sufficiently low **positive** temperature. Even exact low-temperature asymptotics and selection of a translation-invariant limit do not settle that question.

## Proof map

1. [Pressure and lower bound](pressure.md). An isolated vacancy changes a row's pairing parity; one isolated transverse dimer changes two neighboring rows together. The leading operator is a chain of coupled bits. We first take the thermodynamic limit in both directions.
2. [Matching upper bound](upper.md). Large changes of orientation are allowed. Their boundaries determine how to cut the background into strips of both orientations. Transverse dimers crossing strip divisions must be priced as whole objects. A local source lets the same estimate test pairing patterns.
3. [Open chain](chain.md). Strictly above the crossover the limiting operator is free hopping after flipping alternate bits. The spectral calculation and the stability argument fix all finite row-pattern probabilities in the limiting horizontal component. For example the probability that adjacent rows choose equal physical pairing parity tends in that component to 1/2 + 2/π², about 0.702642.
4. [Gibbs consequences](gibbs.md). A conditional partition-function comparison gives defect densities for periodic Gibbs laws. For fixed μ > 2b it also identifies the only possible limits of laws with a common period lattice as mixtures of two explicitly specified translation-invariant distributions. The proof does not assert that each such mixture is attained. It does not identify the row law at equality.
5. [Crossover bounds](crossover.md). At μ = 2b the pressure constant is a different chain limit, strictly between 0.769 and 0.773. Only this sharper numerical enclosure uses integer witnesses.

## Reproduce

Run from this folder with Python 3.12.3. The first three checks use only the standard library. The fourth uses NumPy 2.5.5 with Python integers; the last uses NumPy 2.5.5 and SciPy 1.18.1 and is approximate.

```text
python3 verify.py
python3 geometry.py
python3 bounds.py
python3 recheck.py
python3 spectrum.py
```

* [verify.py](verify.py) enumerates all 207,771 matchings on four small tori and compares all 182 nonzero coefficients in two independent counts, then checks the two-column single-event operators for 2, 3, 6, 9 and 12 rows. Deduplicating a fully vertical column gives a wrong count and is detected. These small tori test energies and matching multiplicities, not the no-short-winding assumption in the contour proof.
* [geometry.py](geometry.py) checks 541 matchings on 12-by-12 tori with strip width 4, including periodic wrap, transverse crossings and missed slices. It computes the raw interaction, removes the short components and checks the remaining energy charge. This is a finite stress test, not exhaustive on that size.
* [bounds.py](bounds.py) checks positive upper and product lower witnesses, rejecting four mutations. [recheck.py](recheck.py) independently uses staggered tensor operations and unrounded integer iteration.
* [spectrum.py](spectrum.py) compares direct bit-matrix eigensolutions at even widths through 10 against the sine-mode energy and all word probabilities from determinants. The largest absolute energy error and largest sum of absolute probability errors were below 2e-15 in our run. Forgetting to flip alternate sites and allowing all paired flips are detected. At width 2 the wrong coupled operator has the same largest eigenvalue: the code additionally checks the trace of its square.

These checks test normalization, geometry, spectral identities and the explicit enclosure. The infinite-volume bounds, limit exchanges and observables require the arguments in the notes.
