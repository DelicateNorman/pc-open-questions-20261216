# Joint qubit testing at half power

[Question and sources](statement.md) · [Selected research runs](trace.jsonl)

All bounds here are proposed for review. For a known coherent qubit null against an unknown state in a polar cap, write $h_n=(\sqrt{19}/10)^n$. At even sizes, the best test based just on measuring the population on each copy costs order $h_n/\sqrt n$ in worst false acceptance. We obtain order $h_n/n$ with joint measurements. **The limit of the ratio to this latter scale is the open question.** The comparison does not rule out other local strategies.

* [Lower bound and classical benchmark](lower.md). A single common phase is used across all copies. This produces a legitimate prior over tensor powers, including their within-count coherence.
* [Upper bound](predictor.md). A graph projection in each large-spin sector reduces the sensitivity of the test to amplitudes at the count threshold. The tail estimate is a classical bit-flip probability. The proof needs no finite-size extrapolation of optimized errors.
* [Where the question came from](first.md). We give separate arguments for the leading composite exponent, a fixed measurement repeated on blocks, and the adaptive quantum-memory policy in Ng [1]. For the instance here $K=D((1/2,1/2)\|(19/20,1/20))=-\log(19/100)/2$, so $h_n=e^{-nK}$. None of these rates decides the prefactor. These arguments are not prerequisites for the order bounds.
* [Two copies](two.md). A rational primal and dual comparison for the actual binary testing game, covering complex alternatives. No assumption of an optimal measurement ansatz enters the converse.

## Reproducing the checks

Run the following from this directory with Python 3.12, assertions enabled:

```sh
python3 -B verify.py witness.json
python3 -B controls.py
python3 -B counts.py
python3 -B full.py
python3 -B recover.py
python3 -B pinching.py
python3 -B modes.py
```

The first three use only the standard library. [verify.py](verify.py) checks any proposed JSON bracket of the form in [witness.json](witness.json). The integers a, b, x, t have common denominator 10 to the power places. The strict endpoints have numerators floor and floor + 1 with denominator 10 to the power digits. Both exponents must lie in 1 through 150, and the checker limits absolute integer inputs to 10^180. Rejection means this particular certificate failed; a different one may still prove the bracket. [controls.py](controls.py) tests corrupted certificates as well as valid changes of scale and precision. [counts.py](counts.py) checks the likelihood ratios, classical count benchmark and the thermal diagonal and tail estimates by direct enumeration of numbers of flipped bits.

[full.py](full.py) uses SymPy 1.14.0 to verify the supplied bracket independently on full tensors. [recover.py](recover.py) uses mpmath 1.3.0 to reconstruct the data from stationarity at the cap boundary with the null power constraint active. This is a numerical search, not part of the certificate. [pinching.py](pinching.py) and [modes.py](modes.py) use NumPy 2.5.5 to test the phase identities and spin projection estimates at small sizes. The latter tests selected finite strips, not the eventual asymptotic cutoff. Neither floating point experiments nor the two-copy certificate prove asymptotics.
