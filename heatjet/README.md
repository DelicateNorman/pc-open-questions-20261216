# Planar Fisher information under heat diffusion

[Problem and sources](statement.md) · [Transfer and finite-profile descent](periodic.md) · [Lower certificate](lower.md) · [Upper witness](upper.md)

We submit an improved bracket for review: **0.9267641 < c* < 0.941766650120608**. We do not know the sharp value. The margin on the upper side relative to the previous example is of order 10⁻¹⁴.

## Replay

Run from this directory with Python 3.12, assertions enabled and python-flint 0.9.0. The upper witness is self-contained. For the lower bound use the [arXiv v1 source archive of Abu-Ajamieh and Huo](https://arxiv.org/src/2610.20653v1) as data. We check the SHA-256 of the JSON certificate member, not the packaging. Only that member is read. No external program from the archive is run.

```sh
python3 -B verify.py witness.json
curl -fL https://arxiv.org/src/2610.20653v1 -o heat-source.tar
python3 -B lower.py heat-source.tar
python3 -B audit.py heat-source.tar
python3 -B controls.py heat-source.tar
g++ -O3 -std=c++17 grid.cpp -o grid
python3 -B recover.py ./grid
```

- [verify.py](verify.py) checks a rational threshold (numerator, denominator) and the profile specified in [witness.json](witness.json). The orbit convention and positivity test are explained in [upper.md](upper.md).
- [lower.py](lower.py) checks the source identity and [the new adjustment](adjustments.json) exactly. The prior data are in `anc/code/tensor_lower_6_1_0_1_4_align_3_2_certificate.json`, SHA-256 `afd1ac286b0bc36ca50604de8f6b7e54d1a2a4a2e59e7859e58da26b00b2dffa`.
- [audit.py](audit.py) checks characteristic polynomials and samples the differential identity by a different method. [controls.py](controls.py) tests negative cases and fifth-mode variations.
- [recover.py](recover.py) with [grid.cpp](grid.cpp) recomputes the three upper integrals via heat differentiation and signed integer reconstruction.

## Optional discovery runs

[fit.py](fit.py) and [search.py](search.py) use NumPy 2.5.5 and SciPy 1.18.1 as well. These generated the fixed data in our environment. Numerical searches may vary across machines; verification uses the stored rational witnesses, not tolerances.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B fit.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B search.py heat-source.tar generated.json
```

The first prints the upper record on the last line. The second writes a fresh lower adjustment file after checking the full polynomial identity and positive definiteness. The earlier authors' matrices, field and denominator are credited to [1] in the statement. [Dated research excerpts](trace.jsonl) record selected checks.
