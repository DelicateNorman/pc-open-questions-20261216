# Can a finite cover delay the first Lee–Yang zero?

This is [Yusuke Watanabe's Conjecture 1](https://arxiv.org/pdf/2612.02542v1), with positive couplings and uniform imaginary field. We give a finite separator test, plus an exact benchmark for **all three-sheeted covers of the cube at one coupling**. No conclusion for all graphs or arbitrary couplings follows from that benchmark.

## Testing a proposed strict reversal

Run from this directory with Python 3.12.3. Only the optional Sturm calculation uses SymPy (1.14.0).

```sh
python3 -B verify.py cube.json
python3 -B controls.py
python3 -B sweep.py --sturm
```

To test another example, replace [cube.json](cube.json). The base has numbered vertices starting at zero. Each edge record consists of its two distinct endpoints, positive integers $p<q$ representing $\tanh J=p/q$, and a permutation of the sheets, also numbered from zero. If the entry at $s$ is $t$, join sheet $s$ of the first endpoint to sheet $t$ of the second. This constructs a cover with the same coupling on each lift. Parallel edges are separate records. The base must be connected; the cover need not be. A list of nonidentity permutations alone need not define a nontrivial cover.

Use a pair of positive integers $[a,b]$ as a trial separator for **squared tangents**, not the field itself. The checker returns strict reversal, strict decrease, equality **at the separator**, or inconclusive. A strict reversal would refute the conjecture. For equality, triviality needs a separate check: each component must project isomorphically for the cover to be trivial, equivalently each component must have the base's vertex count. A strict order admits a rational separator, but the code does not search for it. Running time and memory can be exponential.

### Why a single integer sign list suffices

Put $u=\tan^2 t$ for $0\le t<\pi/2$. For a graph $X$ on $n$ vertices, write $\partial A$ for the odd-degree vertices of an edge subset. Consider

$$
P_X(u)=\sum_{A\subseteq E}(-u)^{|\partial A|/2}
   \prod_{e\in A}p_e\prod_{e\notin A}q_e .
$$

Expanding the interaction factors $1+(p_e/q_e)\sigma_i\sigma_j$ and the field factors $1+i\sigma_i\tan t$, summing over spins forces the selected field factors to occur exactly at $\partial A$. The partition function at field $it$ equals $P_X(u)$ times $2^n\cos^n(t)\prod_e(\cosh J_e/q_e)$. The DP in [verify.py](verify.py) records odd parity on vertices still incident to unprocessed edges, counting odd vertices at their last edge. Evenness of the final count follows from the handshaking lemma.

All roots of $P_X$ are strictly positive real numbers. Indeed $P_X(0)>0$, and at $u=-1$ it is a sum of positive terms. For any other root choose complex $t$ with $\tan^2 t=u$ (the only omitted finite value of the square is $-1$). The Lee–Yang theorem forces $it$ to be purely imaginary, so $t$ is real. A constant polynomial corresponds to no zero before $\pi/2$; we use $+\infty$ for its first squared tangent. Otherwise the least root is $\tan^2 t_X$.

Let $D=\deg P_X$. Expand $Q(z)=b^D P_X((a-z)/b)$. Its leading coefficient is positive. If any coefficient is negative, $Q$ must have a positive root: otherwise all its roots would be real and nonpositive, so its linear factors would give only nonnegative coefficients. Conversely a polynomial with nonnegative coefficients and positive leading coefficient cannot vanish at a positive $z$. A positive root is exactly an earlier root of $P_X$. Thus:

* Some negative coefficient: the first root is strictly below $a/b$.
* No negative coefficient and zero constant term: the first root equals $a/b$.
* Otherwise: it is above $a/b$ (including infinity).

In particular a sign test of just the constant term can miss an even number of earlier roots. [controls.py](controls.py) tests such a case, repeated roots, equality at the cut, an isolated vertex, a nonidentity labeling of a trivial cover and nine malformed inputs. It also checks 64 polynomial calculations by summing all spins directly with nonuniform couplings on a graph with parallel edges and its double covers.

## Finite result and replay

Let $G=Q_3$ be the cube and $J_e=\log 2$ on every edge, so $\tanh J_e=3/5$. For every nontrivial three-sheeted cover,

$$
\tan^2 t_H<1/32<\tan^2 t_G .
$$

Here are the enumeration and the independent checks behind this finite assertion.

1. Label vertices by three-bit integers. Take as parent of each nonzero label the result of clearing its lowest set bit. Label sheets along this tree by lifting paths from the root. All seven tree-edge permutations are then identities; the five remaining edges oriented toward the larger endpoint have $6^5=7776$ assignments. These need not be inequivalent covers.
2. The components correspond to the orbits of the five permutations on three sheets: tree paths transport without changing a sheet and a chord realizes its permutation. There is one all-identity assignment. Each choice of a single common fixed sheet gives $2^5-1=31$ nonidentity assignments; the other 7,682 are connected.
3. [sweep.py](sweep.py) relabels bits by coordinate permutations and flips, renormalizes the tree by path lifting, and conjugates by each root-sheet permutation. These changes induce isomorphic weighted graphs. The code checks that its representative sets include their seeds, are disjoint and exhaust every assignment. There are 73 connected classes, five of type $2+1$ and one trivial class under these operations.
4. For each representative and the base, the parity calculation is checked against an independent spin sum. Condition on the spins in one bipartition. Each opposite vertex gives a linear polynomial in a marker for the number of negative spins, with integer edge factors $q+p\sigma_i\sigma_j$. The packed integer radix exceeds $2^n\prod_e(q_e+p_e)$, bounding every coefficient, so there is no carry. For $k$ negative spins, expand $(1-iy)^k(1+iy)^{n-k}$, divide the spin sum by $2^n$ and read off the coefficients of $u=y^2$. Every coefficient agrees.
5. The sign lists give the displayed strict inequalities. The trivial polynomial is exactly the cube of the base polynomial. As a further check, exact Sturm counts show no endpoint roots, zero roots on $[0,1/32]$ for the base and trivial class and one for each of the 78 other classes. The sample file twists one edge by a three-cycle.

## Interpretation and status

[Watanabe, Theorem A.1(ii), Remark A.2 and Corollary 11.9](https://arxiv.org/pdf/2612.02542v1) give two different implications. For each sheet count the **universal weak inequality** reduces to simple bipartite cubic graphs at $J=\log 2$ (choose girth bound 3 and cyclic connectivity parameter 1; $2\tanh J=6/5>1$). The universal weak inequality in turn implies the equality clause. This does not infer strictness from a single weak comparison. These reductions are cited, not reproved.

Checked on 16 December 2026: Commons, GitHub issues and repositories, arXiv, OpenAlex and DataCite. Related public work includes a [seven-vertex result including the complete bipartite graph with parts 3 and 4](https://github.com/Kazeshima/solved-problems/blob/66356f42da49b607c03d789658cc5fc80afdb701/problems/ising-k34/paper.tex), [four specified lifts with two varying couplings](https://github.com/andyst-dev/conjecture-hunting/blob/e7bac065dbb8967c787eab51a97093b84ec91ee2/cases/watanabe-first-zero/CASE.md), [restricted graph families](https://github.com/sparklesviii23/solved-conjectures/blob/f0c1cd029de59b23763f9e3e8995742f70d05da2/research/lee-yang-covering/README.md) and [Cao and Xiao on random lifts](https://doi.org/10.5281/zenodo.25270017). The latter scope is from the DataCite abstract. These are scope checks, not independent proof reviews. None of these claims settles every graph and every cover. Searches cannot establish the absence of another result.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), Commons proposers, equal supervision and computing resources (50% each). The research conjecture is Watanabe's. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, code and drafting. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to the cited sources.
