# Opposite green crossings

[Question and references](statement.md) · [Selected research runs](trace.jsonl)

The conjecture of David J. Wei [1] concerns two crossings **of the same color** in a random open meandric box. We submit the following partial results for review. We do not settle the unconditioned probability inequality for all sizes.

* [Contact certificate](contacts.md): an upper bound proving the quarter inequality through size 736, and an asymptotic showing why this sufficient condition ultimately fails.
* [Arc geometry](paths.md): a formula in terms of cut positions among black paths, and two independent algorithms to count all the sign pairs giving both crossings.
* [Conditional association](conditional.md): the desired covariance sign at fixed internal green partitions, and an exact obstruction to simply averaging that inequality.

## Reproduction

From this directory with Python 3.12 and assertions enabled:

```sh
python3 -B verify.py range.json
python3 -B controls.py
python3 -B series.py
python3 -B green.py
python3 -B strands.py
python3 -B small.py
python3 -B flags.py
```

Only [series.py](series.py) needs an external package (gmpy2 2.3.2). The [verifier](verify.py) uses the standard library. It checks **every** size through the integer `through` in [range.json](range.json) (allowed range 1–1024), testing the contact event, not a decimal approximation of it. Each row [n, x] in `brackets` records the floor of 10^12 times the contact probability; `next_misses` says whether the next size fails the sufficient condition. The cutoff is for this certificate only. [controls.py](controls.py) tests errors and valid alternate data.

[green.py](green.py) counts both crossings by the green components. [strands.py](strands.py) counts black ties and halves their number. Their exact joint counts out of 2^(4n−2) are:

| n | Count |
|---:|---:|
| 1 | 1 |
| 2 | 14 |
| 3 | 208 |
| 4 | 3,158 |
| 5 | 48,520 |
| 6 | 751,112 |
| 7 | 11,688,448 |
| 8 | 182,588,606 |
| 9 | 2,860,646,480 |
| 10 | 44,922,138,048 |

The first six match [1, Table 1]. To check a specific size use `python3 -B green.py 8`, replacing 8 as desired. This exact transfer grows rapidly; it is not a practical method to compute the joint probability near 736. A counterexample there or beyond would need other evidence. [small.py](small.py) constructs both colored graphs directly, checks the individual black crossing rules and compares contact counts through size five. [flags.py](flags.py) checks all single walks through size eight against the boundary choices and reproduces the example at two. It also finds that changing only the third upper step from minus to plus at size four destroys 520 occurrences of A and creates eight across all backgrounds. Direct coordinatewise monotonicity of A in the original signs is therefore unavailable.
