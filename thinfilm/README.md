# Higher-order entropy for a thin viscous film

[Open problem and sources](statement.md) · [Order obstruction](bound.md) · [Redacted research excerpts](trace.jsonl)

Hilder and Jansen ask for an admissible entropy for every $n>9/4$. The proposed question covers the open interval up to their existence theorem. Our result for review extends their **necessary** order bound to polynomial densities of orders one through six without a genericity restriction. Its inputs include their travelling-wave existence and adjoint equation, not the correctness of a numerical optimizer. It leaves all orders above six and the general non-polynomial class to consider.

## Checking the sign obstruction

For the exceptional class in §4 of the proof, test a finite cosine polynomial $u(x)=\sum_{j=0}^K a_j\cos(jx)$. A certificate is the JSON list of integer coefficients including $a_0$, which must vanish for $u$ to have a periodic primitive. For example use [witness.json](witness.json). From this directory:

~~~sh
python3 -B verify.py witness.json
python3 -B replay.py witness.json
python3 -B controls.py
~~~

[verify.py](verify.py) uses only the Python standard library. Both checkers return 0 only for a nonzero squared norm and a **strictly negative** sign in §4, and 1 for invalid data or failure of this test. Resource failures do not count as verdicts. This is a checker for ruling out one leading term, not for certifying or rejecting an arbitrary entropy.

Write $W=u u^{(4)}-u'u'''$. For the Fourier coefficients of $2u$, the ordered pair of frequencies $i,j$ contributes multiplier $j^4-ij^3$ at their sum. For the directional derivative in direction $u^{(4)}$ the multiplier gets a further factor $i^4+j^4$. Contract opposite frequencies to get the constant term. Working with $2u$ instead of $u$ contributes a factor of 16 to both quartic expressions.

The [independent replay](replay.py) sets $z=\cos x$. In this variable the second derivative is $(1-z^2)\partial_z^2-z\partial_z$, and the product of two first derivatives carries a factor $1-z^2$. Represent $\cos(jx)$ by the Chebyshev recurrence, polarize the quadratic $W$ by subtraction, and integrate using $\langle z^{2k}\rangle=4^{-k}\binom{2k}k$ and zero odd moments. Both methods give

~~~text
16 times mean W^2: 9106567025918535352
16 times mean W DW[u4]: -716884344849750576232
~~~

[Controls](controls.py) check signs and scaling under six changes of amplitude and frequency, and require both methods to reject nine bad inputs. The nonzero-mean control originally came from a search which did not force a periodic primitive. A negative sign alone was not enough. The retained witness comes from a separate constrained search followed by integer rounding and exact verification.

## Checking the ranks

~~~sh
python3 -B jet.py
python3 -B polarize.py
~~~

The [real derivative calculation](jet.py) and the [symmetric polynomial calculation](polarize.py) independently print the order, ordinary degree, quotient dimension and rank in 21 cases. See §3 of [the proof](bound.md) for both constructions. They use exact algebra; the only deficit is one dimension at order six and degree four. The real calculation also substitutes the proposed generator of that line. The conclusion does not extend by simply extrapolating the table.

Tested with Python 3.12.3 and SymPy 1.14.0 with assertions enabled. NumPy and SciPy were used during exploration. The checks concern the mathematical obstruction, not a simulation of film dynamics. We did not rerun the authors' high-order existence certificates.

## Status and attribution

On 16 December 2026 we checked the Commons collections, GitHub proposals and repositories, the source preprint and its supplementary repository, arXiv, OpenAlex including citing records, DataCite and Hexagon. Results on finite-time rupture below exponent one, or entropy inequalities for other equations, do not settle this interval. These searches may miss relevant work.

The conjecture is due to Bastian Hilder and Jonas Jansen. Commons proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, code, checks and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
