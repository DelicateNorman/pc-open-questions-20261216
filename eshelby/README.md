# The double eigenvalue in the strong Eshelby problem

[Problem and primary references](statement.md) · [Research tool excerpts](trace.jsonl)

A transformation strain is prescribed once, throughout a single inclusion. Must a uniform response imply an ellipsoid? This is the existing question of Yuan, Huang and Wang, also recorded as EL01-R1. The notes below are arguments submitted for review. They do not resolve the global question.

## Reading the proofs

1. [Two potential tests](fields.md) recover the full condition, without replacing the single material by two.
2. [Local theorem at the ball](local.md) covers every fixed admissible choice of the material and eigenstress. It uses the [elastic energy estimate](shape.md) and [weighted harmonic decomposition](modes.md). In a radial neighborhood one must first remove ellipsoid motions. Even after that, a first-order test alone misses modes at special ratios. Two orders of axial differentiation give incompatible requirements on a single coefficient of a putative correction.
3. [Other ellipsoids](ellipsoid.md) gives a finite degree cutoff for testing any fixed positive ratio and identifies an at-most-countable set of possible exceptions. A flagged ratio is not a counterexample. These are local results in the stated smooth topology, with no uniform radius in the stress or aspect ratio.
4. [Rotation test](rotation.md) uses second moments instead of smallness for part of the parameter range. Intersection with the rotation axis is used only in the last implication.

The proofs are self-contained as to the shape calculations; they use standard facts from Fourier analysis, elasticity, Sobolev spaces and spherical harmonics, and the rotation proof invokes the classical inverse Newton theorem. Earlier ellipsoid perturbation work includes [Markenscoff (1998)](https://doi.org/10.1115/1.2791923), and [Huang et al.](https://doi.org/10.1007/s00707-010-0375-9) study the Eshelby tensor for weakly nonspherical inclusions. We use neither as a proof for the fixed-stress quantifier. We make no priority claim.

## Reproduction and limits

Run in this folder with Python 3.12.3. The first two programs use only the standard library.

```text
python3 verify.py
python3 kernel.py
python3 probe.py
```

* [verify.py](verify.py) computes 273 weighted ridge integrals using monomial moments in seven dimensions. It checks the spectral weights, exceptional modes and nonzero two-equation determinants through degree parameter L = 24, and rejects four changed inputs.
* [kernel.py](kernel.py) independently expands the real-space Newton kernel and the axial second derivative of the distance kernel. It fits the two free zonal coefficients by the two Newton tests, then computes the remaining incompatibility using the other kernel for L = 3 through 32. With first-order profile Re((x+iy)^L), the first two normalized gaps are −8/231 and 64/6435.
* [probe.py](probe.py) needs NumPy 2.5.5 and SciPy 1.18.1. It compares 60 direct linear-system solves with the potential formula, including singular stresses and a negative Lamé parameter. Two spherical quadrature grids check the integration by parts identity on four maps including a tilted ellipsoid and a nonsymmetric matrix. The largest absolute errors were below 1e-12 in this run; flipping signs produces errors greater than one. These are floating-point diagnostics.

The finite checks do not prove the general estimates, decide uniformity for arbitrary bodies, or certify the full conjecture. See the proofs for the unbounded degrees and for the passage from linearized tests to exact shapes.
