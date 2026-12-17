# Five-qubit elliptic contextuality

[Question and references](statement.md) · [Selected research excerpts](trace.jsonl)

We supply a 7087-violation assignment, reproducing the upper bound in [2], and a computer-assisted lower bound of 6528 for review. The lower bound uses [arithmetic restrictions](arithmetic.md), a [rank constraint](rank.md) and a [finite polynomial enumeration](enumeration.md). The two bounds do not match.

## Reproduce the checks

Run here with Python 3.12.3, NumPy 2.5.5 and python-flint 0.9.0. The assignment verifier itself uses only the standard library.

~~~sh
python -B verify.py
OPENBLAS_NUM_THREADS=1 python -B boundary.py
OPENBLAS_NUM_THREADS=1 python -B sieve.py 6501 6528 > first.txt
OPENBLAS_NUM_THREADS=1 python -B sturm.py 6501 6528 > second.txt
diff -u counts.txt first.txt
diff -u counts.txt second.txt
~~~

* [verify.py](verify.py) enumerates lines in binary coordinates. [witness.txt](witness.txt) contains one bit per retained label in increasing integer order, zero for $+1$ and one for $-1$. The integer is $x+32z$ where each mask has bit zero least significant. To check another proposed count, run `python -B verify.py FILE COUNT`. This verifies equality to the stated count, not minimality.
* [boundary.py](boundary.py) includes [matrices.py](matrices.py), which uses the symmetry with complex conjugation to select the Pauli matrices and directly multiplies them to identify contexts and signs. Matrix entries in the finite lookup and square tests are exactly representable Gaussian integers (absolute components and intermediate integer sums far below $2^{53}$); higher powers are computed with Python integers. The program checks three actual spectra, the 6528 spectral control and rejection of four polynomials containing nonreal roots.
* [sieve.py](sieve.py) and [sturm.py](sturm.py) run separate traversals. Each line of [counts.txt](counts.txt) lists a violation count, the numbers of surviving coefficient prefixes at successive degrees starting with four, and the final count after the rank filter. These counts are for polynomials, not assignments. The 6528 row is a positive control. No root multiplicity is assumed.

## Search and limits

The [optional search](search.cpp) is a seeded local search with a temporary ban on re-flipping recent choices. It prints improving assignments only below a threshold, as count, zero-based run, zero-based iteration and bit string. On the tested platform (g++ 13.3.0) the supplied assignment was obtained at run 1, iteration 819:

~~~sh
g++ -O3 -std=c++20 search.cpp -o search
./search 60 36000
~~~

On 17 December 2026 UTC we compared the current arXiv PDFs of [1,2] with the cited versions, checked the referenced author materials, OpenAlex citations, Zenodo, Crossref, DataCite DOI records, GitHub, Hexagon and Commons. Broad DataCite searches timed out. We used the 6501 Kramers bound from [3,4], not just the 5775 section bound of [1]. [Jonah's discussion of the section relaxation](https://doi.org/10.5281/zenodo.23524332) also distinguishes spectral bounds from stronger integer arguments. A [16 December manuscript](https://doi.org/10.5281/zenodo.25264936) includes the general elliptic spectral estimate. The five-qubit **hyperbolic** result 6975 in [1] concerns a different set of labels.

An exact assignment is readily verified, whereas the proof of the arithmetic constraints needs mathematical review. The computations are not a formal verification. No exhaustive literature or priority claim is intended.
