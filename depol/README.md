# Exact output majorization: four qubits

[Full problem and references](statement.md) · [Selected research runs](trace.jsonl)

The general conjecture is due to Song, Wang, Tomamichel and Fang [1]. We submit a partial result for review: at four qubits the product output majorizes every output for 14/41 ≤ p ≤ 4/3. At rank two our interval starts at 2/11. These are sufficient thresholds.

* [Four-qubit proof](layers.md). Reduce to an inequality between deficits of the two-body and three-body sums for a common projection. This argument covers the other ranks analytically and includes the reversed single-site spectrum.
* [Three-copy proof](certificate.md). Use the same input twice and the projection, or its complement, once. Quadratic forms on this space give a rational certificate valid for all inputs. In this note “three copies” describes the proof device, not the number of channel uses.

## Verify the partial result

In this directory, with Python 3.12 and assertions enabled:

```sh
python3 -B verify.py rays.json
python3 -B controls.py
python3 -B direct.py
python3 -B finite.py
python3 -B noise.py
```

The first two programs use only the standard library. [verify.py](verify.py) takes a JSON object with keys 2, 3, 4, one per rank. Each value is a list of 15 pairs: block number 0–29 and a signed integer vector with entries bounded in magnitude by one million. See [rays.json](rays.json). The checker solves a rational coefficient system, verifies the exact identity and checks all bounds on the multipliers. [controls.py](controls.py) tries malformed inputs, dependent directions and valid equivalent certificates.

[direct.py](direct.py) rederives the identities from permutations without importing the checker. [finite.py](finite.py) tests the separate counterexample code. [noise.py](noise.py) compares the Pauli and reduced-state calculations numerically and tests the weighted sums. These use SymPy 1.14.0 and/or NumPy 2.5.5. Optional: [search.py](search.py) also uses SciPy 1.18.1 and Clarabel 0.11.1 to look for vectors. Save its standard output as JSON, then check it. Floating point solver choices can change the output; no solver is needed to verify the included file.

## Test a possible counterexample

Run `python3 -B counterexample.py proposed.json` with SymPy. The [program](counterexample.py) certifies only a strictly positive gap using a specified subspace. The JSON keys are:

* **d, n**: integers with d ≥ 2, n ≥ 1 and d to the power n at most 64. Dense exact matrices may be slow even within that limit.
* **p**: two integers [numerator, positive denominator] in the physical range.
* **state**: a nonzero vector, in lexicographic order, one [real, imaginary] integer pair per basis string.
* **span**: a nonempty list of independent vectors in that same format, fewer than the full dimension.

Numerical pair entries are limited to absolute value 10^80. The state is normalized internally. For the matrix B of span columns, the projector is B times the inverse of its Gram matrix times the adjoint of B. Its tested probability is a lower bound on the sum of the largest rank(B) eigenvalues. Rejection is inconclusive. The finite cutoffs are implementation limits only.

For example this is a valid **equality control** which should be rejected with gap zero:

```json
{"d":2,"n":2,"p":[4,3],"state":[[1,0],[0,0],[0,0],[0,0]],"span":[[[0,0],[0,0],[0,0],[1,0]]]}
```
