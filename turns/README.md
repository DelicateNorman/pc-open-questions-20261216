# An open non-Hermitian chain with a circular complex potential

[Problem and reference](statement.md) · [Redacted UTC tool records](trace.jsonl)

Shapiro [1] proposed the history formula. We ask for its spectral
conclusion on the family of proper circular arcs, with the sampled
potential written explicitly. The following results are for review:

- [No persistent ties](phases.md) addresses one of the hypotheses of
  Theorem 10.6. In conjunction with the cited switching estimates this
  would give the limit in the specific arc of Corollary 10.16.
- [Two crossings](finite.md) explains the integral formulation and
  exhibits a region in which Theorem 10.10's common inverse condition
  fails. No switching asymptotics for this region are assumed or proved.
- [Three samples](examples.json) have different minimizing histories
  and rigorous finite bounds. They cannot decide the proposed limit.

Use Python 3.12 with assertions enabled, from this directory:

```
python -m pip install python-flint==0.9.0
python verify.py examples.json
python controls.py
python -m pip install sympy==1.14.0 numpy==2.5.5 scipy==1.18.1
python identities.py
python direct.py
```

[verify.py](verify.py) takes a JSON list of 1 to 20 cases for the fixed
arc and hopping in the two-crossing note. The real and imaginary energy
coordinates, strict cost gap, lower and upper potential bounds (lo, hi)
and strict bound on the scaled absolute residual are rational pairs
with positive denominator. The word must be uniquely optimal by more
than the gap. N is an integer from 1 to 4096. Failure can reflect
insufficient separation or precision. [controls.py](controls.py)
includes overstated bounds and other negative cases.

[identities.py](identities.py) checks rational identities and the finite
classification of switches. [direct.py](direct.py) uses separate real
integrals, finite differences and dense complex matrices at three smaller
sizes. Those floating-point diagnostics are not part of the certificate.
The analytic argument requires review including the input from [1].
