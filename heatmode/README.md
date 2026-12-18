# Does oscillatory instability precede stationary penetrative convection?

Take fixed temperatures, no slip, internal heating and no rotation. The upper fraction d of the layer is unstably stratified. The open range here is 0 < d < 1/2, where the stable sublayer is thicker than the unstable one. We ask whether a temporally oscillating neutral mode can occur at or below the **global** stationary threshold.

Submitted for review:

* [Model and compact bounds](model.md), [mechanical factorization](half.md) and [exchange argument](exchange.md). We get stationary onset at equal wall temperatures, for d above 1/2 up to 1, and in a nonquantified interval just below 1/2 uniform in Prandtl number. This does not settle the full range.
* [Shooting and error analysis](shooting.md) and [all-wave-number stationary brackets](brackets.md). The scaled stationary threshold is provably nonmonotone on the three samples taken in order. A stationary bracket by itself does not exclude an earlier oscillatory instability.
* [UTC tool excerpts](trace.jsonl). Tests used Python 3.12.3, python-flint 0.9.0, and for the diagnostic scan NumPy 2.5.5 and SciPy 1.18.1. Run from this folder with assertions enabled.

```
python3 verify.py
python3 scalar.py
python3 modes.py
python3 controls.py
python3 preempt.py
python3 galerkin.py
```

## Checking a possible counterexample

[verify.py](verify.py) checks [bounds.json](bounds.json) or a supplied list of brackets using [minors.py](minors.py). Row fields: d, N, Q, Rmax, L, B, lower R, upper R, splitting q, witness q. The five fields N through B are positive integers. The other fields are rational strings; q is **squared** horizontal wave number. The wave number split is just an aid to coefficient positivity, not a claimed minimizer. [scalar.py](scalar.py) independently checks endpoint signs for the supplied file.

[modes.py](modes.py) checks [disks.json](disks.json) or another list of disks, using Taylor coefficients with complex ball arithmetic and Rouché's theorem. Row fields: d, q, R, Prandtl number, real center, imaginary center, radius (rational strings); N, L, B (positive integers); and one of decaying-real, growing-real, decaying-pair or growing-pair. The disks are in the original growth rate σ. For d=2/5, q=26.0044, Prandtl number 1 the examples locate a damped conjugate pair and a decaying real mode at R=115275.22, and a growing real mode at R=115275.23. These are individual modes only.

[preempt.py](preempt.py) accepts one file with a pair [bracket row, disk row]. A verified growing mode at heating at most the strict stationary lower bound, with matching d in the open range, implies earlier oscillatory neutrality by continuity, even if the growing mode has become real. No such pair is known to us. With no arguments this script checks that none of the example pairings meets the necessary input conditions. [Controls](controls.py) reject 30 invalid inputs, signs and mode claims. The certificate format is sufficient, not necessary; in particular an exact tie needs a different argument.

## Search only

[galerkin.py](galerkin.py) forms a polynomial Galerkin pencil using shifted Legendre polynomials for the first derivative of temperature (degrees 1 to N−1) and second derivative of vertical velocity (degrees 2 to N−2). Integrating from the lower boundary gives the opposite wall conditions by orthogonality to constants and, for velocity, also linear functions. Matrices use Legendre orthogonality and the three-term recurrence for multiplication by the vertical coordinate. At N=28 and 42 the script estimates a stationary minimum over 1 < kd < 3, then scans nine fractions, five Prandtl numbers, eight wave numbers and two subthreshold ratios per resolution. No growing mode appeared there. The thinnest layer is sensitive to resolution; neither these scans nor initial slower sine truncations are certificates.
