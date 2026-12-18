# Directional memory of equal planar vortices

[Question and sources](statement.md). Conjecture 1.1 is due to **Emanuele Caglioti and Marco Cecchini**. Our accompanying results are submitted for review:

- [A simultaneous polynomial test](range.md) for the conjecture and [an angular clock on a finite cover](clock.md), including the case of maximal nonresonant tori.
- [A bound for every N](quadrupole.md) and [an improved four-vortex certificate](four.md) for one moment. These constrain the size of a possible bias. Neither proves that the bias is zero.

From this directory with Python 3.12:

```sh
python3 -B verify.py witness.json 3/125
python3 -B controls.py
python3 -B gaussian.py
python3 -B pairs.py
```

The first two use only the standard library. The [verifier](verify.py) accepts a [trial](witness.json) and a strict rational upper threshold for the **mean square** of the limiting quadrupole at $N=4$. See the [derivation and input format](four.md). It and the [negative controls](controls.py) use [sphere monomials](polys.py). The [independent Gaussian calculation](gaussian.py) and [pair checks](pairs.py) use SymPy 1.14.0. Run without optimization so the auxiliary assertions are enabled.

Optional: [fit.py](fit.py) uses NumPy 2.5.5 to search for coefficients; set `OPENBLAS_NUM_THREADS=1` for a small single-thread run. The final Gram matrix is ill-conditioned. No floating-point fit or decimal printout is used as proof. The [recorded excerpts](trace.jsonl) include both exact computations. This package does not certify convergence of a sequence of witnesses or the full conjecture.
