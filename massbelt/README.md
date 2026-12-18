# Resource cost of closing a planar Dirac gap

We use the scalar Keller problem of [Gontier and Van Den Bosch](https://arxiv.org/pdf/2610.36240v1) at free mass one. For fixed finite p > 2 the cost is the integral of |V|^p required to bring the spectrum into [−λ,λ]. Normalize by π Cₚ log(1/λ)/λ, with Cₚ = p^p/(p−1)^(p−1).

We submit the following arguments for review:

* [Radial lower bound](radial.md). Every angular channel and either energy sign are included, with no monotonicity, compact support or positivity hypothesis on a real radial potential.
* [Geometry](geometry.md) and [edge trial](edge.md). The normalized radial infimum tends to one, while the unrestricted limsup is at most one half. The two sides use the same reversed-mass strip, and their quasimodes may overlap. Their sum requires only a local normal chart, not a globally embedded collar. Whether one half is sharp without symmetry restrictions is the question.
* Thus for all sufficiently small λ there is strict separation of radial and unrestricted costs. In the notation of the paper, the unrestricted minimum norm at target λ is the inverse of its strictly decreasing gap curve by Theorems 1.1 and 1.2. The attained optimizer at that budget cannot be radial about any center, and this holds for every sufficiently large budget. These statements do not determine the transition threshold, number of petals, or sign of an optimizer.
* [Explicit separation](finite.md) for p = 3 and λ ≤ exp(−1000); [annulus check](matching.md) via an independent eigenvalue equation.

Run from this directory with Python 3.12.3 and assertions enabled. The first two commands use the standard library. The last two use SymPy 1.14.0 and python-flint 0.9.0 respectively.

```
python3 verify.py
python3 controls.py
python3 algebra.py
python3 annulus.py
```

[verify.py](verify.py) checks the rational inequalities for [parameters.json](parameters.json) or an alternative path. The inputs are a lower threshold for log(1/λ), the annular loss η, trial excess ε, power in R = λ^(−bulge), radial lower and belt upper multipliers. The sufficiency checks need not be necessary. The analytic argument itself requires expert review.

[controls.py](controls.py) includes twelve invalid records or inadequate margins. [algebra.py](algebra.py) checks the Cartesian derivative and angular equations symbolically, including the exchange of components, the sign of the Riccati forcing, three wrong-factor controls, and the end-template derivatives. [annulus.py](annulus.py) checks strict signs by ball arithmetic. [Selected UTC tool excerpts](trace.jsonl).
