# Jammed square-lattice configurations

[Question and references](statement.md) · [Selected UTC tool excerpts](trace.jsonl)

The uniqueness and density questions are due to Wang, Barg and
Kashyap [1, §7]. These notes present a density result for review.
They **do not resolve uniqueness**.

* [Local certificate proof](density.md): strict occupation bounds for
  translation-invariant Gibbs measures at unit activity.
* [Typical square averages](averages.md): cancellation, conditional
  independence, an exponential tail bound and an almost-sure conclusion
  for every Gibbs measure, without choosing a phase.
* [Uniqueness tests](uniqueness.md): an equivalent limiting condition
  and a sufficient finite coupling certificate, in the spirit of [3].
  We do not have a block satisfying the latter.
* [cuts.txt](cuts.txt): integer coefficients for two local functions.

Run the commands below from this directory. We used g++ 13.3.0 and
Python 3.12.3 with assertions enabled. The verification works entirely in
integer arithmetic, with no scientific Python packages needed.

## Primary check

```
g++ -O2 -Wall -Wextra -std=c++17 verify.cpp -o check
./check cuts.txt
python3 controls.py ./check
```

The first verification enumerates by checkerboard color. Expect 4,208,078
states in 373,204 oriented groups; minimum strict slacks 1,928 and 1,562;
largest group 144. [controls.py](controls.py) checks nine malformed
inputs and five invalid coefficient tables.

To test another table, supply a text file with four decimal integers
per line: occupied perimeter mask, uncovered perimeter mask, lower
coefficient, upper coefficient. See [the encoding](density.md). Masks
use 22 bits and must be disjoint. Keys must be distinct. Coefficients
are bounded by 30,000 in absolute value. Missing keys give zero.
Use only canonical keys; entries outside those queried have no effect.
The verifier requires the stated window counts and both minimum
slacks strictly above the largest group size. A failed check rules
out neither a different certificate nor uniqueness.

## Independent enumeration and optional discovery

```
g++ -O2 -Wall -Wextra -std=c++17 rows.cpp -o rows
./rows > matrix.txt
python3 rows.py < matrix.txt
python3 small.py
```

[rows.cpp](rows.cpp) uses seven-bit independent rows instead of
checkerboard subsets. [rows.py](rows.py) checks 47,462 symmetry classes
with the same total number of patterns and 29,767 strip keys.
The secondary minimum slacks (in its own normalization) are 3,972
and 888.

[small.py](small.py) works with literal coordinate sets. It counts
5,864 surviving five-square patterns before corner tests and 4,883
after testing all choices of outside witnesses, matching [2, Example 5.1].
An independent choice of these witnesses suffices: all interior and
perimeter sites are already occupied or dominated, so greedily extend
outside. The main proof permits extra classes with no legal extension;
their inequalities too are checked.

Optional: `python3 search.py < matrix.txt` uses NumPy 2.5.5 and
SciPy 1.18.1 to seek a table and write a new file candidate.txt.
Different optimizers or versions can produce different results. Confirm
any new table with the primary check. No optimality of these bounds or
convergence of a numerical solver is needed.
