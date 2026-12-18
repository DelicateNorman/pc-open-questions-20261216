# How noisy is diffusive entanglement growth?

The fluctuation direction and numerical observation are from [Shou, Iosue, Wang, Galitski and Gorshkov, v2, §1.5 and Fig. 4](https://arxiv.org/abs/2604.14277v2). The following arguments are submitted for review. They do **not** prove an order-one variance at fixed nonzero squeezing.

There are n = 8d+4 modes, left half of size k, and d periods. Within each period first pair (1,2), (3,4), …, then pair (2,3), (4,5), … with phases on the two end sites. Use independent Haar gates in U(2) or U(1) as appropriate. U is the full unitary with the first layer on the right. B is the upper right block of U times its transpose. For equal input squeezing s, twice the Rényi-2 entropy is log det(I + a B B†), a = sinh²(2s). We study T = Tr(B B†), its derivative at zero in a.

* [Mean and phases](mean.md): exact scalar walk with a sticky meeting rule; mean √(2d/π) − 1/4 + O(1/√d).
* [One column](spread.md) → [projection estimates](entry.md) → [response variance and all fixed moments](variance.md). This also gives bounds on typical entropy at fixed squeezing.
* [Equal response, different entropies](obstruction.md): why a pointwise scalar replacement can fail.
* [One period](one.md): full variance at a = 1, a rational enclosure.

Run from here under Python 3.12; only the last script uses NumPy (tested 2.5.5). No network. Run without -O.

```
python3 verify.py
python3 controls.py
python3 twirl.py
python3 direct.py
python3 fixed.py
python3 matrix.py
```

[verify.py](verify.py) recomputes the exact [benchmark](benchmark.json) with the permutation method, walk and one-period bound. Optional argument: an alternative JSON record of the same schema. Ordered rows: period, mean T, variance of the phase average A, expected conditional phase variance, variance T. Fractions are canonical strings. The full entropy bounds are lo/scale and hi/scale rounded outwards. The checker is deliberately limited to these finite data. [controls.py](controls.py) also checks 256 coefficients against a scaled integer walk, detailed balance on 9,330 transitions, and 26 malformed or incorrect records.

Two independent Haar integrations give the same response means and total variances at d = 1, 2, 3:

1. [direct.py](direct.py) expands products of entries of U Uᵀ and their conjugates from the last layer toward the identity. For each gate, row and column counts must match in the plain and conjugate factors by diagonal phase invariance. The standard two-complex-coordinate parametrization in [one.md](one.md) then leaves a sign from the lower-left entries and a beta integral for the squared magnitudes. An even translation preserves the matchings. The cross block has bandwidth at most 4d. This is the slower check.
2. [twirl.py](twirl.py) works from the input toward the cut projection in the phase decomposition. For m copies at a gate the Haar conjugation average is the orthogonal projection onto the span of permutation matrices acting on m tensor factors (Schur–Weyl duality). Gram–Schmidt uses exact fractions, retaining 1, 2, 5, 14 independent vectors at m = 1 through 4. Outside the remaining cone a row of the projection is deterministic. No random sampling enters either integration.

[fixed.py](fixed.py) uses exact moments. [matrix.py](matrix.py) uses independent floating covariance and singular-value calculations, an order-sensitive four-mode test, an adjoint negative control, the swap examples and Gauss–Legendre plus periodic quadrature. It is diagnostic, not a rigorous interval calculation. [Tool excerpts](trace.jsonl) include runs of these checks.
