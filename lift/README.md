# What does the annealed cover growth select?

The [question and references](statement.md) specialize Huang and Vontobel's Conjecture 28 to positive definite local matrices. A single random permutation carries the two indices of a double edge together. The conjecture concerns an arithmetic average, not a typical lift or an average of logarithms. The research question belongs to the cited authors. The following arguments are submitted for review as **partial results**.

## Proof route

1. [Exchange and deletion](switch.md): sandwiching with an unnormalized Bell operator switches partners. Applying the identity to a whole layer expresses the adjacent ratio by a bounded local contraction.
2. [Environments](upper.md): separate permutation symmetry, tomography and a one-edge identity force subsequential environments to be mixtures of products of BP messages. This bounds the growth by the largest fixed-point value. The transpose convention is derived explicitly.
3. [Selection](selection.md): two deletions control upward crossings of the inverse ratio. Stationarity and Sard's theorem then imply convergence to a fixed-point value. **Which** value remains open when the values differ.
4. [Lower bound](lower.md): a permutation frame dominates a compressed operator. If a maximizing fixed point satisfies the stated integral criterion (in particular if all filtered leg marginals are maximally mixed), the limit equals the maximum. The [star test](obstruction.md) shows why a naive unitary estimate for general filters does not prove this for every input.
5. [Seven edges](example.md): a complex, nonseparable example has exactly five fixed points and a unique maximizing assignment covered by the lower bound. [Singular boundary](boundary.md): the interpretation of zero overlaps matters outside the question.

The proof uses ordinary finite-dimensional linear algebra, Brouwer's and Sard's theorems, and, in the sufficient lower bound, Schur–Weyl duality and the orthogonality relations for irreducible representations of finite groups. Quantifier elimination is only needed for the optional strengthening from empty interior to finiteness.

## Finite checks

From this folder run the following with Python 3.12.3, NumPy 2.5.5 and SymPy 1.14.0 (versions used here).

~~~sh
python -B exchange.py
python -B transpose.py
python -B ratios.py
python -B verify.py
python -B filter.py
python -B example.py
python -B boundary.py
~~~

- [exchange.py](exchange.py) tests all entries of the single-edge exchange and deletion identities at ten size pairs. It rejects omission of the Bell correction. Counts are at most $5!$ before contraction and the dimension is at most four; these tests use 64-bit integers.
- [transpose.py](transpose.py) compares explicit paired summation on a complex two-edge path with matrix BP. Both give $730$; omitting the transpose fails. Noncommuting matrices test the inverse bond reductions independently.
- [ratios.py](ratios.py) compares brute-force matching sums to cycle traces, their first variation, and single and double deletions. For one to three sheets the averages are $63,5007,380025$ and the marked contractions are $16,1368,101756$. The enumeration uses small Gaussian integers in binary64, with a bound checked against $2^{52}$; the trace and derivative calculations are symbolic.
- [verify.py](verify.py) computes exact projections from independent columns and uses rational Schur complements. Nine comparisons pass; nine inflated lower bounds fail. The PSD test includes a zero-diagonal indefinite matrix and two complex controls.
- [filter.py](filter.py) evaluates the star directly in three filter placements. Two violate the proposed automatic modulus bound. This is a diagnostic, not a violation of the graph-cover equality.
- [example.py](example.py) verifies the fixed polynomial, counts real roots and checks the strict comparison identity. It compares sparse matrix summation with a component expansion for one and two sheets, grouping the latter by the number of swapped edges. The averages are $55314104/131769$ and $3156466663524785/34726138722$.
- [boundary.py](boundary.py) checks the allowed eigenrays and cycle enumeration through eight sheets for the singular triangle.

These controls address signs, indices, finite identities and special examples. No finite list of cover degrees verifies the asymptotic claim. The [trajectory](trace.jsonl) contains selected timestamped research outputs, with the actions described in words. The source numbers in these notes refer to the [statement](statement.md).
