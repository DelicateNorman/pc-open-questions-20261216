# Odd viscosity on the cubic three-torus

[Question and sources](statement.md). The exact threshold is posed in Li, Li and Sun [1]. The following partial results are for review:

1. [Spectral overlap](affinity.md): a probability inequality proved by averaging cosines and checking a scalar inequality on the full half-line.
2. [PDE input](cubic.md): how this changes the weighted cubic estimate. We use the row estimate from [1,2] as a cited result. We inspected the three linked Lean files, challenge and solution definitions at the pinned revision, including the metric and price normalization. We have **not** rebuilt that Lean project, verified all its intermediate estimates or formalized our argument.
3. [Eight closed rectangles](regions.md): the energy argument, finite certificates, infinite tail and continuation. Each rectangle permits any real odd viscosity.
4. [Endpoint](endpoint.md): for force radius below 2.035 and arbitrary initial radius, reduction to a compact set of possible breakdown coefficients. Neither its nonemptiness nor a general sharp formula is asserted.

## Reproduce the arithmetic

Run from this directory with Python 3.12.3. The four checks need only the standard library.

~~~sh
python -B verify.py
python -B interval.py
python -B faces.py
python -B recheck.py
~~~

The [polynomial check](verify.py) and [direct interval check](interval.py) give independent proofs of the scalar bound. The [face verifier](faces.py) checks [817 lines of certificates](faces.txt), including two flat kinetic pieces. The [second verifier](recheck.py) compares the endpoints by integer squaring and checks that both methods reject five bad plans. Its direct tests do not use the first method's estimates. Decimal diagnostics in the output are not used for acceptance. The mathematical deductions and the cited input require review.

The optional [search](search_faces.py) uses NumPy 2.5.5 to print candidate faces to standard output. The checker does not depend on reproducing that search. SciPy was used in exploration to choose weights. None of the figures represents an extrapolation from a finite-mode simulation.

On 17 December 2026 UTC we checked the current arXiv PDF against the version cited, recent related papers, OpenAlex citations, DataCite, Crossref, GitHub, Zenodo, Hexagon, and Commons issues and problem catalogs. In particular PC-713, PC-736, PC-964 and PC-965 ask about ordinary viscosity or different domains or data classes, not the parameter threshold in [1]. We found no general determination; no exhaustive priority claim is intended. See the [research excerpts](trace.jsonl).
