# Residual thermal entropy shift at a scalar fixed point

[Precise question and sources](statement.md). See [finite-rank identities](gap.md), [the asymptotic construction](blocks.md) and [a matching lower bound under a spectral hypothesis](one.md). These are submitted for review. The general sharp bound is the question.

## Checking finite examples

From this directory (Python 3.12, standard library):
```sh
python3 verify.py cases.json
python3 controls.py
python3 generate.py
```

The input to [verify.py](verify.py) is a nonempty JSON list as in [cases.json](cases.json). Each entry has two positive integer ranks `m,n` and two intervals `r,scaled_gap`. Each interval is a pair of endpoints given as [integer numerator, positive integer denominator]. A successful check certifies **existence** of a root in the first interval with $N(1-Q)$ in the second. It does not check uniqueness. The opposite signs of the continuous residual in [blocks.md](blocks.md) suffice. For $0<r<3$ we have $u>r^2$, hence a positive definite coupling matrix. For finite examples we do not require $r>1$; that condition is on the limiting parameter in the growing-ranks construction. For example, the ordered $(1,18)$ root lies below 1.

In these units $u=a/b$ increases in $r$. The code encloses $\beta/b=nr-(m+2)u$ and $L/b=n(n+2-mr)-m\beta/b$, checks both positive and uses $Q=(\beta/b)^2/(u L/b)$. The proof of global minimization holds whenever these checks succeed. The [generator](generate.py) instead predicts intervals from $2\beta+6n(a-g)$ and then requires the direct checker to accept. It uses integer square roots for rounding the two ranks. The [controls](controls.py) regenerate the data, test altered and malformed certificates, and reject an actual root with the wrong mass sign at $(1,17)$. At $N=10^{15}$ the certified interval is $[50.1278905895,50.1278905898]$. Finite intervals are not a proof of a limit.

## Cross-checks

Using NumPy 2.5.5, SciPy 1.18.1 and SymPy 1.14.0, run without Python's optimization flag:
```sh
python3 algebra.py
python3 dense.py
python3 three.py
```

* [Symbolic calculation](algebra.py): eliminate both ranks by the two polynomial relations, compare with [2, Eq. (3.28)], evaluate the limits and factor the derivative. The integer-rank existence argument is in the notes.
* [Direct tensors](dense.py): solve the original three equations numerically without the one-variable reduction. Build all entries and check permutations, contractions, the ray identity, leading-mode expansion and row bounds at five small rank pairs. Also test a rotated product including a one-field fixed point and three free fields.
* [Three-block search](three.py): exploratory only. See [method and limits](probe.md).

[Redacted tool records](trace.jsonl). No finite script checks the general spectral proof or classifies all fixed points.
