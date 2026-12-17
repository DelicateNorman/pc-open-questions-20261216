# Phase selection from locally predictable Ising fields

[Question and sources](statement.md) · [Selected redacted UTC tool records](trace.jsonl)

The inverse-radius prediction condition is the new question. Our partial
result for review reaches exponents in a right neighborhood of one half.
It builds on the periodic corridor argument of Köppl and Steenbeck [1],
the low-temperature estimates of Gheissari and Sly [2] and the polynomial
mixing theorem of Ganguly and Gheissari [3]. The claims are conditional
on those mathematical inputs; we have not independently proved them.

1. [Local tiles](tiles.md) replace a globally shifted grid with a
   translation-equivariant partition determined by nearby labels.
2. [Stationary comparison](squares.md) gives uniform control for
   all arrangements of the separated square interiors.
3. [Two stages](stages.md) combine two sizes and then construct one
   initial law with arbitrarily high plus density. Its annealed evolution
   approaches both Gibbs phases along different sequences of times.
4. [Coding obstruction](obstruction.md) bounds the error for **any**
   independent-label representation of this constructed law.
5. [Finite test](claim-info.md) specializes the obstruction to one
   pair of sizes, without using any physical mixing theorem.

From this directory, use Python 3.12 with assertions enabled. No packages
outside the standard library are needed.

```
python verify.py claim.json
python coarse.py
python geometry.py
python controls.py
```

[verify.py](verify.py) accepts the three integer fields in
[claim.json](claim.json). The exponents k and m must be even with
64 ≤ m < k ≤ 384. The strict error claim is 2^power / 2^k, with
0 ≤ power < k. The rule, coupling condition and test radius are those
in the finite note. No exponentially large configuration is materialized.
Rejection means that this sufficient test did not certify the claim.

[coarse.py](coarse.py) uses only coarse estimates at the supplied
sizes. [geometry.py](geometry.py) counts small window overlaps, row
alignments and collar erosions. [controls.py](controls.py) includes
overstated bounds and invalid inputs. These checks cannot replace
review of the analytic proof or decide the inverse-radius question.
