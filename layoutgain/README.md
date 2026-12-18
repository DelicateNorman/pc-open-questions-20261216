# Can site ordering exploit weak bond disorder to first order?

[Problem and references](statement.md). The Hamiltonian-weighted extension cost is from Pineda-Jiménez, Scardicchio and Collura. Here we take square-root distances, two exchange strengths and an open square, and compare the adaptive minimum with the best disorder-blind mean.

Submitted for review:

* [Clean limit, concentration and order of limits](limits.md)
* [Constructive gain via adjustable tile boundaries](seams.md)
* [Upper bound for fixed-width boundary shifts](strips.md)
* [Equivalent near-optimum criterion and size of a precomputed family](menu.md)

These results leave the unrestricted linear response open.

## Exact certificates

Run in this folder with Python 3.12, standard library, assertions enabled:
```sh
python3 verify.py profiles.json
python3 controls.py
python3 grid.py
python3 switch.py
python3 finite.py
python3 replay.py
```

[verify.py](verify.py) takes a nonempty JSON list, see [profiles.json](profiles.json). Each entry has `delta` and `gain` given as [integer numerator, positive denominator]. Each of `first` and `second` is a list of [displacement, run length] pairs with displacements in $-1,0,1$. The side length $k$ must agree (cap 20,000), every profile must preserve area, and the first and last two shifts are zero. See [the construction](seams.md) for the orientation.

For two different crossing sets $A,B$ of equal cardinality $b$, let $d=|A\triangle B|$. Their total weight difference has law $\delta S_d$; common edges cancel. The mean of the cheaper weight is exactly
$$
 b-\frac{\delta}{2}d\binom{d}{d/2}2^{-d}.
$$
The checker requires `gain` to be positive and at most one minus this expression divided by $k$. By the embedding argument, the verified number is a lower bound on the **liminf of the relative gain** at that fixed disorder. Success says nothing about optimality or any particular finite lattice size. The sample profiles include a direct jump from $+1$ to $-1$, in which both options can share tangential edges; the checker counts the symmetric difference explicitly.

[controls.py](controls.py) checks integer inequalities in the proof, negative controls, small sign enumerations and a direct binomial sum. [grid.py](grid.py) reconstructs the grid by reassigning sites simultaneously; checks area, adjacency, crossing counts, and dependence of each crossing set only on its own side across 544 global configurations. [switch.py](switch.py) checks the clipped recurrence by binary enumeration and propagates exact state counts for increments given by differences of two signs.

## A finite-size trap

For $0<\delta\le1/200$, the exact finite gains at $L=2,3$ are linear. The slopes are
$$
 \frac{14(\sqrt3-1)}{16(3+\sqrt3)},\qquad
 \frac{-7192+1880\sqrt3+5312\sqrt5}{4096(8+2\sqrt3+2\sqrt5)} .
$$
These are about $0.13536$ and $0.12167$. They do not determine the large-size response.

[finite.py](finite.py) enumerates the $24$ and $362{,}880$ permutations. Clean costs are collected as coefficient vectors in the basis $(1,\sqrt2,\sqrt3,\sqrt5,\sqrt6,\sqrt7)$. Integer square roots give outward enclosures in units of $10^{-18}$ including for signed sums. Distinct vectors competing for the minimum must be separated by the enclosures or the run fails. There are eight minimizers at each size, with four distinct length vectors. The next costs are $2+2\sqrt2$ and $7+4\sqrt3+\sqrt5$. At both sizes $201 C_L$ is strictly below $199$ times the next cost. Thus even the largest perturbation of a minimizing cost is below the smallest possible perturbation of a non-minimizing one in this interval. For each of the $16$ or $4096$ sign configurations it suffices to minimize the slope over the four length vectors. Negate the average and divide by $C_L$.

[replay.py](replay.py) independently assigns labels in increasing order with pruning by unfinished edges, and uses 60-digit arithmetic to sum the perturbed minima at $1/200$ and $1/1000$. This is a numerical check, not needed for the integer proof.

[Redacted records of runs](trace.jsonl). The codes check finite components of the arguments, not the asymptotic proofs as a whole.
