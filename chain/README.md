# High moments in an exponential spin chain

[Question and references](statement.md) · [Selected research runs](trace.jsonl)

Each occupied spin can flip another one with an amplitude that halves per unit of distance. The chain includes all distances. We ask for the sharp iterated-logarithm prefactor in the infinite-temperature spectral moments of a local flip. The following results are proposed for review.

1. [Weighted growth trees](trees.md): the minimum combined cost of long jumps and ordering constraints is asymptotic to ξ k L(k). Here L is the number of logarithms specified in the question. [hooks.py](hooks.py) checks the hook sums on small trees by a separate recursion over subsets.
2. [Moment bounds](moments.md): the all-zero state gives limiting prefactor 1 in our normalization. The normalized trace and operator norms have the same root asymptotics, with prefactor between 1 and 2. We do not determine the open limit.
3. [Optional extension](threshold.md): a proposed criterion on decay envelopes for entire evolution for all interactions in a one-dimensional class. This is distinct from evaluating the prefactor.
4. [Checks and limitations](checks.md): energy per site, infinite-volume moments and two obstructions to a direct lower bound. The moment computations take the thermodynamic limit at fixed order. Neither these checks nor slowly varying finite-volume estimates predict the limiting constant reliably.

## Run from this directory

Python 3.12 with assertions enabled. These four checks use only the standard library:

```sh
python3 -B verify.py energy.json
python3 -B controls.py
python3 -B hooks.py
python3 -B loops.py
```

[verify.py](verify.py) accepts a certificate in the format of [energy.json](energy.json). The keys are size (2 through 13), left and right (integer numerator and positive denominator pairs), block (one nonzero vector with 2^size integer entries), and majorant (2^size − 1 strictly positive integers, skipping the vacuum). Entries of vectors and fraction pairs have absolute value at most 10^60. Site i is bit i from the least significant bit, starting at zero. Rejection means that these data fail the sufficient tests. [controls.py](controls.py) tries false bounds as well as malformed and equivalent data.

The following independent checks use NumPy 2.5.5 and SymPy 1.14.0:

```sh
python3 -B tensor.py
python3 -B interpolate.py
python3 -B square.py
```

[tensor.py](tensor.py) uses reduced density matrices and tensor actions. [interpolate.py](interpolate.py) checks the first three rows of the [Pauli walk](loops.py) table and [square.py](square.py) checks the fourth. The optional [search.py](search.py) uses SciPy 1.18.1 for floating point eigenvectors; save its standard output to another JSON file and verify separately. Only the integer certificate is used in the proof.
