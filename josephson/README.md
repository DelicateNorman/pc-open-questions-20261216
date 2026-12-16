# A finite-temperature window for the normalized quartic response

[Open question and references](statement.md) · [Three-frequency inequality](matrix.md) · [Scalar comparison](comparison.md) · [Physical example](example.md) · [Research excerpts](trace.jsonl)

**Proposed partial result for review.** In the model of Akhmerov [1], for arbitrary finite dimension and positive finite inverse temperature, we obtain
$$
0.02063885 < \sup \alpha_r(\beta) \le 0.0857 .
$$
The left side uses one actual Hamiltonian. The right side improves the bound $7/80$ of [1, Eq. (58)]. The two estimates do not coincide.

A frequency-by-frequency speed limit [1] gives a useful scalar relaxation, but it permits a sequence with $\alpha_r>0.08663$. We use that the **same** analytic contraction must generate the data at the first frequency and its multiples 7 and 13, and again at 9 and 17. Two clipped inequalities obtained this way let us change the comparison sum. The proof does not assume that transmissions decrease with frequency, that channels decouple, or that the corresponding singular vectors are constant.

## Reproduce

Run from this directory with Python 3.12.3. The first three files require only the standard library.

~~~text
python3 -B verify.py
python3 -B example.py
python3 -B controls.py
python3 -B polynomial.py
python3 -B spectrum.py
python3 -B matrices.py
~~~

* [verify.py](verify.py) proves the two required scalar signs by rational chord bounds on 743 subintervals and a midpoint estimate from 701. [polynomial.py](polynomial.py) separately uses sign tests on integer polynomials on 62 subintervals and a Bernoulli estimate from 91 (python-flint 0.9.0). All proof decisions use exact or outward-rounded comparisons, not the printed decimals.
* [example.py](example.py) bounds the physical example by direct rational summation plus a tail estimate. [spectrum.py](spectrum.py) independently differentiates the spectral free energy numerically (mpmath 1.3.0). Only the first is used for the lower bound.
* [controls.py](controls.py) tests for incorrect signs and six invalid certificate choices. For the abstract rapidity $\max(0,\log(11/(2r)))$ on odd nodes, it computes $\alpha_r\simeq0.086631589$. The logarithmic speed limit holds but vanishing at 7 and 13 forces $\|A(1)\|\le9/14$ by our matrix inequality, whereas the graph forces at least $9/13$. This is a control on the relaxation, **not** a junction.
* [matrices.py](matrices.py) checks the algebra numerically on 123 matrix examples at nine frequencies, with 60 independent BdG determinant comparisons (NumPy 2.5.5, SciPy 1.18.1). Some cases are general analytic contractions used only to stress-test the matrix lemmas. These diagnostics do not prove a dimension-independent theorem.

## Context

We use the physical representation and sorted-rapidity estimate of [1], not a local rerun of its Lean formalization. The archive [2], version 1.0, contains the rank-one construction and a ChatGPT discussion in the file beginning with “close-upper-bound-gap” under agent-logs/chatgpt. It discusses a graph formulation, the speed-only thermal ceiling near 0.08663183, and tighter **zero-temperature** estimates. We do not rely on claims in that discussion. In particular no sum-to-integral transfer of a zero-temperature optimum is assumed. The physical example here uses newly optimized rational parameters in the chiral family of [2].
