# Finite-time density of an equal-weight one-hole state

The fixed-circumference question belongs to [Kaneko, Motegi and Sato (KMS), equations (33), (34) and §7](https://arxiv.org/pdf/2611.25343v1). The quantum construction and form factors are from the literature, notably [Sato et al.](https://doi.org/10.1088/1367-2630/18/7/075008). These notes are proposed **partial results for review**, not a claim to have proved the fixed-positive-Λ conjecture. We take the established Bethe eigenstate and density determinant formulas as input.

* [Roots, transfer bounds and the phase choice](roots.md): strict positivity for adjacent density form factors in the cited convention by interlacing, partial fractions and a graph Laplacian.
* [Mode reduction](reduction.md) and [reflection](reflection.md): a time-independent absolute tail, a compact moment characterization and an endpoint estimate. All **odd** centered tests follow. The unresolved part includes the even tests starting with the mass of each mode. The unweighted velocity average does not determine them.
* [A joint limit theorem](joint.md) with [uniform transition estimates](spacing.md) and [two-mode concentration](contact.md). When N tends to infinity and NΛ⁴ tends to zero, a moving, angularly resolved limit is shared by the quantum and classical densities on every compact time interval. Both depend on time, even in the moving frame. The condition rules out every fixed positive Λ. KMS Appendix B.3 treats the fixed-N weak-coupling expansion and the small-ring static GP profile; the estimates here address the joint limit. No claim about infinite-time variance.

The units follow by measuring length in healing lengths and dividing energy by the product of physical mean density and physical coupling. For physical length L, density n and coupling g one has L=N/n, g=Λ²n/N², dimensionless circumference Λ, dimensionless coupling c=g/√(gn)=Λ/N and scaled time τ=gn t. The physical observation point is L/2+y/√(gn). With q=2π/Λ, keep the **plus** sign on time evolution of a bra and the midpoint factor (−1) to the mode number.

## Reproduction and finite certificate

Tested with Python 3.12.3, python-flint 0.9.0, mpmath 1.3.0, NumPy 2.5.5 and SciPy 1.18.1. Run in this directory, with assertions enabled. Only python-flint is needed for the first command.

    python certify.py sample.json
    python controls.py
    python finite.py
    python pair.py
    python dynamics.py
    python classical.py
    python audit.py

[certify.py](certify.py) checks a **finite** instance, not the conjecture. The [sample](sample.json) certifies 0.786212527319 < R₇(2,1/2) < 0.786212527321 at Λ=20. Inputs: N from 2 to 12; Lambda, y and tau as integer pairs [numerator, positive denominator] of size at most a million in magnitude, positive Lambda and nonnegative tau. Each row p of roots (zero-based) gives N ordered centers in units of 10⁻⁶⁴. The claimed strict density bounds lo and hi are integers in units of 10⁻¹², separated by 1 to 4 units. Integers are limited to 90 digits. The verifier checks the parameters **in the file**; compare them to the desired instance.

For the Bethe map, comparing a center vector to the unique true root vector at a maximum positive displacement makes the difference of the phase sums nonnegative. At a minimum negative displacement use the reverse inequality. Hence the infinity norm of the error is at most the maximum absolute residual divided by Λ. The checker encloses the residual with Arb and requires this quotient below 10⁻⁵⁰. It then evaluates the full determinant (KMS (6)) and the paired sum (8) on enlarged balls at 384-bit precision, including the phases. A zero-containing cross product, unresolved sign, excessive overestimation, or failed residual test is **not certified**, not evidence of a false mathematical claim. The certificate is conditional on the input determinant theorem. Very close roots or large time phases may need different working precision.

## Cross-checks and failure cases

* [controls.py](controls.py) constructs bounds using the reversed tree formula and complex plane waves; it rewrites sample.json. Five cases passed the interval check. Twenty-eight invalid cases were rejected, including displaced roots, swapped labels, altered times, false ranges, missing data, a duplicate key and a Boolean integer substitute.
* [finite.py](finite.py) compares the density determinant, explicit Prüfer enumeration and a reversed directed minor on 105 pairs (2–6 particles, three lengths) at 72 decimal digits. An early tree expression omitted a divisor (the product of the residues), exposed by the two-particle test and corrected. Non-adjacent interlacing fails and is not used. [pair.py](pair.py) also computes the two-body matrix element by direct relative-coordinate contact matching and integration at six lengths.
* [dynamics.py](dynamics.py) checks 252 pairs and 216 space-time points at 80 decimal digits. Wrong time sign, missing midpoint and dropping the unpaired endpoint are distinguishable at 144, 216 and 96 points, respectively, at threshold 10⁻⁶.
* [classical.py](classical.py) compares Carlson integrals, Jacobi spatial quadrature, both windings and the nome formula at four lengths. At Λ=20 the initial central mean is about 0.249335, consistent with KMS Fig. 3. [audit.py](audit.py) tests 182,620 ordered configurations by integer arithmetic and checks the moving-frame frequency with Legendre integrals, plus the Bessel transform of the limiting amplitude. Initially, sampling β almost up to 1 at finite q left the allowed domain. We now solve for the actual endpoint before sampling, keeping a negative control. Other than the explicit interval checks and integer identities these numerical comparisons are diagnostics only.

[Research excerpts](trace.jsonl) are a redacted selection of timestamped tool events with short action descriptions, not a complete transcript. Documentation and data: CC BY 4.0. Code: Apache-2.0. Prepared for Physics Commons by Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.
