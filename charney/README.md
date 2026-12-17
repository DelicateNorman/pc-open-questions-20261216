# Can the entire temperature record distinguish bounded flows?

We propose an exact injectivity problem for the ordinary Laplacian equations in [Fossella et al., §II, (1)](https://arxiv.org/pdf/2611.04795v1). It is motivated by the much older Charney question. The choice of a mean-zero, complete, uniformly bounded solution class on this torus, and the exact alternative to be decided, are our formulation. No equivalence with synchronization of a particular algorithm is claimed.

Use the $2\pi$-periodic square, scalar fluctuation $\theta$, velocity $u$, strictly positive coefficients and the equations in [transport.md](transport.md). Compare two smooth solutions defined for all real times, each uniformly bounded in $H^2$, with identical $\theta$. The open question is whether their velocities must agree. Here are three independent sufficient conditions, submitted as partial arguments for expert review.

1. **Energy criterion.** [band.md](band.md) proves uniqueness if $\beta\gamma\le(\nu+\mu)\kappa$, including the threshold for arbitrary amplitudes. Above that value it gives an explicit criterion using the long-time mean square of $\theta/\gamma$ in the past. With $\nu=\mu=\kappa=1$ and that mean square at most 1, the criterion suffices up to and including $\beta\gamma=52/25$; with the same bound it need not certify $21/10$. There is no claim that loss of the criterion is loss of uniqueness.
2. **Distribution criterion.** Use the circle-valued total-temperature label $S=z-\theta/\gamma\bmod 2\pi$. [transport.md](transport.md) gives an exact contour dissipation law with exponent $2+\kappa/\nu$, implying uniqueness when the area distribution of this label has a time-independent bounded density. It also treats slowly varying distributions under explicit hypotheses. [fibers.md](fibers.md) checks critical points and covers steady or horizontally translating temperatures for every choice of the positive parameters. This distribution is taken over space at each time; it does not mean stationarity of an ensemble.

3. **Local rank criterion.** [local.md](local.md) derives an eight-column test from $S,S_t$. One passing regular space-time point suffices, by [propagation.md](propagation.md). The rank criterion is open and dense among ambient smooth initial data at a fixed point, not asserted to be generic on the subset of complete bounded solutions. The high derivatives are for exact data, not for noisy inversion.

A counterexample would have to evade **all three** arguments. The energy estimate is amplitude dependent above onset, the contour identity has a time-dependent term of indefinite sign, and a nonzero determinant is only sufficient. The forward-only version fails: $\theta=0$ and $u=(C e^{-(\nu n^2+\mu)t}\sin(nz),0)$ solve the equations for any integer $n\ge1$. For $C\ne0$ this solution is unbounded in the past.

## Local certificate format

[jet.py](jet.py) checks an exact local determinant at a point translated to the origin. Use [sample.json](sample.json) for the schema. The only keys are S, St, nu, kappa and det. The first two are lists of terms $[i,j,m,n]$ for coefficient $m/n$ of $x^i z^j$ in the local lift and its time derivative, respectively. These are Taylor **coefficients**, including inverse factorials. Degrees are at most 11 for S and 9 for St. Omitted entries are zero, powers are nonnegative and each pair of powers may occur only once per list. All remaining fields are rational pairs $[m,n]$. Numerators and denominators are integers of at most 250 decimal digits, denominators positive. Require positive nu and kappa and an exactly matching nonzero signed determinant. The buoyancy and drag coefficients are not needed in this rank test.

The program uses the standard Python library. Passing certifies only the local algebra for those inputs, not that a complete solution realizes the data or that the whole problem is solved. Rejection, including a zero determinant, is not evidence of nonuniqueness.

## Checks performed

Tested on Python 3.12.3 and SymPy 1.14.0. Run from this directory, without disabling assertions:

    python -B jet.py sample.json
    python -B curve.py
    python -B controls.py
    python -B audit.py
    python -B balances.py

* [curve.py](curve.py) restricts the original vorticity residual to an implicit curve, differentiating along it via scalar Taylor substitution. The determinant correction is the product of the factorials $0!,\ldots,7!$ times the corresponding nonzero coordinate speed to power 28. [controls.py](controls.py) compares that calculation using the true velocity against the measured jet construction with zero transverse data. It rewrites sample.json. Eighteen comparisons, an extra axis switch, 13 passing nonzero values and 25 rejections, including wrong sign, off by one, critical point and flat contour controls.
* [audit.py](audit.py) checks the energy algebra with a second square completion, the steady vertical mode threshold, 2,432 mode and minimizer checks, and rational bounds for the supercritical examples. Here squared amplitudes in the algebra are for real components; apply it separately to real and imaginary Fourier parts.
* [balances.py](balances.py) integrates exact finite Fourier polynomials in coordinates $(x,S)$ for a curved foliation with area Jacobian one. It tests the raw projected momentum derivative and stretching split against the dissipation calculation at $r=3,5$, with nonzero moving-weight terms in both cases. These are instantaneous compatible scalar tests, not two distinct entire solutions.

[Research excerpts](trace.jsonl) are selected timestamped tool events with short descriptions. Text and data CC BY 4.0; code Apache-2.0. Prepared for Physics Commons by Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.
