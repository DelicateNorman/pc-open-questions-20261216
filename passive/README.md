# Can one trace determine two unknowns?

The [question](statement.md) is the smooth nontrapping three-dimensional version of joint pressure and sound-speed recovery. The results below are partial arguments for review. They do not prove uniqueness or nonuniqueness for general full data.

## Full data

- [Continuation](continuation.md) removes the source term by a meromorphic odd difference. The continued negative branch is not a divergent time integral. A nonzero signed source gives nonzero homogeneous fields for arbitrarily large real positive parameters, even if the leading source mass vanishes.
- [Comparison](layers.md) gives range separation when a possibly sign-changing core is screened by a layer of nonnegative contrast with a sufficiently integrable negative logarithm, after choosing the order of the two speeds. A [subharmonic argument](log.md) handles zeros that defeat a uniform lower bound.
- [Zero-frequency tests](moments.md) and a [nonradial example](flat.md) illustrate the difference between necessary moment identities and full-data uniqueness. The example has a contrast flat along a plane, passes two low tests and still has separated ranges.

The arguments use analytic Fredholm theory, unique continuation for smooth scalar elliptic equations with smooth potentials, and compact Dirichlet resolvent spectral theory. The full-data proof is qualitative. In particular, the large positive Laplace parameter needed in the comparison can depend on the speed pair.

## Finite data

For any prescribed finite Taylor order at zero, the [Borsuk–Ulam argument](finite.md) constructs speeds with distinct full records but identical finite Taylor data at every receiver. These coefficients refer to $U$, the time Laplace transform divided by $z$, analytic near zero. The two speeds can depend on the order. Holding the speeds fixed and matching all orders would be a different result.

[An explicit example](example.md) matches through order five, and its order-six coefficient differs at the north pole. The parameters are deliberately small to permit a simple certified bound on the nonlinear remainder. All free-space Green kernels use the normalization $1/(4\pi |x|)$ at zero.

## Checking the examples

Run from this directory using Python 3.12.3 and SymPy 1.14.0 (tested versions).

~~~sh
python -B verify.py
python -B angular.py
python -B controls.py
python -B flat.py
~~~

- [verify.py](verify.py) accepts two optional rational arguments, an envelope bound $L$ and a positive amplitude $\epsilon$, as integers, fractions or decimal strings. With no arguments it uses the explicit construction. It checks the derivative bound, escape estimate, angular coefficients and strict remainder margin. Failure means only that this certificate did not pass.
- [angular.py](angular.py) recomputes the five angular polynomials by integration in the distance variable and the seven derivative polynomials by formal Taylor series. The resulting sufficient envelope bound is $270055177453201312972801$.
- [controls.py](controls.py) accepts two positive examples and rejects nine false or malformed claims including lower-order leakage, a reflected angular sign, and an uncontrolled cubic contribution.
- [flat.py](flat.py) differentiates the second example in Cartesian coordinates and checks the square completion and both rational bounds, independently of the radial derivation.

These programs test finite inputs to the arguments; they cannot decide general inverse uniqueness. The [research excerpts](trace.jsonl) contain selected timestamped tool results with actions described in words.
