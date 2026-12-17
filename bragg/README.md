# Diffraction for a Sturmian penalty model

[Question and sources](statement.md) · [Zero-temperature stability](stability.md) · [Finite signals and limits](windows.md) · [High-temperature exclusion](hot.md)

We propose a low-temperature diffraction question, with the accompanying arguments submitted for review. The model and the earlier zero-temperature questions are credited in the statement. The stability estimate applies to the specified irrational rotation, and the positive finite-window estimate does not decide the diffraction atom.

From this directory with Python 3.12 and assertions enabled:

```sh
python3 -B verify.py window.json
python3 -B controls.py
python3 -B phase.py
python3 -B words.py
python3 -B direct.py
```

Only the last command needs a package (mpmath 1.3.0). The [finite checker](verify.py) tests a JSON object with exactly four fields. The length is an integer from 5 to 16. The inverse temperature, multiplier and claim are positive rational strings under the keys shown in [window.json](window.json). The output is a rigorous lower bound for the expected finite intensity at that length and inverse temperature for every invariant Gibbs law. See [windows.md](windows.md) for its derivation. Rejection only means this certificate does not suffice.

[rotation.py](rotation.py) works in the quadratic field using integer square roots. The distance condition is equivalent for positive r to equality of the three floors at r minus one, r and r plus one: the central fractional part must be at least the density and less than one minus the density. The upper endpoint cannot occur by irrationality. The lower endpoint occurs at r equal to one.

The other programs check [invalid claims](controls.py), [phase branches and split weights](phase.py), [padded words and carries](words.py), and [direct Fourier sums](direct.py). The high-precision tests are cross-checks. No simulation establishes an infinite-volume result. [Dated research excerpts](trace.jsonl) record selected checks.
