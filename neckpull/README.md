# Interfacial pull on a catenoidal neck

Does the derivative of the relaxed diffuse interfacial energy have exactly one stationary point, a nondegenerate minimum, at every phase contrast? See [model and normalization](model.md). The derivative P is for the half energy per radian, so the full inward pull in these units is 4πP. We impose coexistence on the ends, with no spontaneous curvature or closed-vesicle area constraint.

Submitted for review:

* [Reduction and profile](model.md). Allowing displacement from the waist and angular structure cannot improve this value.
* [Radius response](linear.md). The profile relaxation contributes with the opposite sign to the geometric term in P′.
* [Both tails](ends.md). Strict derivative signs outside (1/sinh 6, 6), a global minimum inside, and sharp narrow-neck equivalents. We have not proved uniqueness or nondegeneracy.
* [Certificate argument](certificate.md). Squared-field convexity and a conformal secant bound enclose the continuum pull from a finite trial. A high middle value between two lower values could refute the conjecture.

## Reproduction

Tested from this directory with Python 3.12.3, python-flint 0.9.0, SymPy 1.14.0, NumPy 2.5.5, SciPy 1.18.1. Use assertions. [UTC tool excerpts](trace.jsonl).

```
python3 verify.py
python3 controls.py
python3 identities.py
python3 profile_bvp.py
python3 inverse.py
```

[verify.py](verify.py) reads [claims.json](claims.json) or a supplied JSON path. Each row is m, a, n (steps per unit conformal length), d (radius spacing), strict lower and upper limits. All entries except the positive integer n are rational numbers in strings. [generate.py](generate.py) proposes three trial profiles per row. Only the interval checks certify them. For parameters beyond the examples the generator may fail; profile data can also be supplied directly to confirm as described in [the certificate](certificate.md).

| m | a=0.1 | a=0.5 | a=2 |
|---|---|---|---|
| 0 | (0.559, 0.566) | (0.420, 0.425) | (0.448, 0.452) |
| 0.92 | (0.660, 0.669) | (0.518, 0.524) | (0.556, 0.562) |
| 0.995 | (0.750, 0.761) | (0.604, 0.611) | (0.651, 0.657) |

[Negative controls](controls.py) test 37 corrupt profiles, arguments and bounds. [Symbolic checks](identities.py) test the differential identities and rational margins.

## Diagnostics only

[Direct method](profile_bvp.py): truncate arclength at 16, solve jointly for the profile and negative radius derivative with zero variation of the boundary data, integrate P and P′. The scan of 28 radii per m detects one sign change for each of m=0, 0.55, 0.92, 0.995; local roots near 0.55758, 0.54026, 0.49116, 0.45471 respectively. The direct method exhausted its mesh in preliminary tests near m=1 and is not used there.

[Inverse method](inverse.py): use w=−log(1−u), k=p/(1−u), and solve for s and log k. Then ds/dw=1/k and d log k/dw=1−s/(kr²)−f(u)/((1−u)k²). At the large-w cutoff approximate k by √(−f′(1)). Check both formulas for P, change cutoff and mesh, and estimate P′ by centered differences. Six contrasts including 0.99999 and 0.9999999999 at ten radii; on the 40 points shared with the direct comparison the largest relative P discrepancy was below 8×10⁻⁸. The solvers share a collocation library but use different systems, coordinates, end conditions and slope estimates. These are consistency checks, not error bounds.
