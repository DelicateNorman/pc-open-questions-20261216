# Delayed waveguide QED: nested pairs at half filling

The model and atomic input are state (V) of [Giovine-López, Quinteros, Barberis-Blostein and Solano](https://arxiv.org/pdf/2612.08708v1). We take the exact projection metric in that paper as the definition. The claims below are submitted for review; the uniform rate question is **not** answered here.

Put 2m atoms on the line, δ = γτ for adjacent emitters, and let F be the full trapping probability for the nested singlet input. There are two different limits.

* [Metric and folding](fold.md) gives a variational formula on one chain of m spins. [First two coefficients](series.md) can be obtained without inverting the large Gram matrix.
* [Polynomial approximation](gaussian.md) and [prefix spin bounds](radial.md) yield the [crossover formula](crossover.md) at δ = λ/m² for bounded λ. The independent-layer estimate (63) of the source is an approximation, not an exact formula. The corrected limiting function Φ has −log Φ(λ)/√λ tending to √(3/2) as λ tends to infinity.
* In the joint regime δ → 0 and m√δ → ∞, the [three-axis block bound](blocks.md) and the [radial trial bound](trial.md) place every limiting rate −log F/(m√δ) between √(3/2) and 3/2. The lower endpoint is attained as a subsequential limit: choose λ = j², then m large enough at each j that F/Φ differs from one by less than 1/j and m ≥ j². The open question is whether every such sequence has that rate.
* The fixed-scale arguments do not give a relative error when Φ is exponentially small. In particular the cutoff radius and the approximation degree in the crossover proof are not uniform in λ.

Run with Python 3.12.3 and python-flint 0.9.0, assertions enabled. Only the final diagnostic uses NumPy (tested 2.5.5).

```
python3 verify.py
python3 controls.py
python3 spin.py
python3 words.py
python3 rotation.py
```

[verify.py](verify.py) checks [values.json](values.json) or a supplied alternative table. Rows are m from 1 to 6, two Taylor coefficients in **δ**, then F at δ = 1/m², 2/m² and 4/m². Use canonical rational strings after the first column. [rumer.py](rumer.py) calculates pairing permanents at m+1 delays by subset recurrence and interpolates the matrix polynomial exactly. [controls.py](controls.py) corrupts 40 records.

[spin.py](spin.py) checks m = 1 through 5 in a different basis at four choices of delay per size. By Schur–Weyl duality the rotation commutant is spanned by site permutations. Exact elimination selects independent columns (dimension checked against the Catalan count). The lowering words are summed by iterating positive maps, separately on the two sides of the spin matrix. The identity corresponds to the nested state and the unnormalized trace requires division by 2^m. Tests use exact fractions before decimal display.

[words.py](words.py) checks the two operator inequalities for all prefix multisets up to length m at m = 2, 3, 4 by rational semidefinite elimination and checks that reversed commutations fail. [rotation.py](rotation.py) compares global and separate axis choices for two centered length-two blocks and an unused spin. Each centered pair of lowering operators is ± one local lowering divided by two, hence the closed block factors used there. This floating diagnostic checks the form order on the invariant subspace only. The finite checks cannot certify the asymptotics. [Selected tool records](trace.jsonl).
