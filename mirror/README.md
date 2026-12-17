# Repeated reflection of a non-Abelian field

[Question and sources](statement.md). The condition comes from Wald and Wang. We ask about unbounded first curvature derivatives on a single small orbit. The following arguments are submitted for review:

1. [Use the rotated curvature on the double](double.md) and [combine the two light-cone fluxes](cones.md) to control growth over finite times.
2. [Strict initial growth](growth.md) excludes exact conservation. [A spherical reduction](sector.md) explains a limitation of the existing resonant examples.
3. [Test a lower bound from certified inputs](certificate.md). From this directory, Python 3.12:

```sh
python3 -B verify.py example.json
python3 -B controls.py
python3 -B tensors.py
```

Only [the tensor checks](tensors.py) need SymPy (tested with 1.14.0). [The verifier](verify.py) checks an arithmetic implication, with [a calibration](example.json) and [negative controls](controls.py). The [run excerpts](trace.jsonl) record finite checks. No program proves the PDE estimates, verifies the analytic input assumptions, or decides the infinite-time question.
