# Do the fewest feasible layers maximize sixth-order acoustic dispersion at fixed fourth-order dispersion?

### Origin

Newly posed from my own research

### Field

Wave physics — one-dimensional periodic media, Bloch dispersion and optimal design

### Statement

A string of unit tension has period one. Fix $0<\delta<1$. Its density $w$ takes the two values $1-\delta$ (light) and $1+\delta$ (heavy), each on half the cell. Allow any finite stack of positive layer widths, including repetitions of a shorter cell. Count layers on the circle, merging adjacent intervals of the same phase, so there are $2m$ alternating layers.

For real phase $k$ near zero let $\lambda(k)$ be the lowest eigenvalue of
$$
 -y''=\lambda w y,\qquad (y,y')(1)=e^{ik}(y,y')(0)
$$
with $y,y'$ continuous at interfaces. Define
$$
 \lambda(k)=k^2+r_1 k^4+r_2 k^6+O(k^8),\qquad F=-48r_1/\delta^2 .
$$
Fix any integer $N\ge3$ and any $1/N^2<F<1/(N-1)^2$. The fewest feasible layers at this $F$ are $2N$.

**Prove or disprove:** for every such $\delta,N,F$, one stack with exactly $2N$ layers attains the supremum of $r_2$ over **all finite stacks** with those same $\delta,F$. The signed coefficient itself is to be maximized. No reflection symmetry is imposed.

### Best known result

The broader question about extremal media for higher dispersion coefficients is motivated by [1, §6]. The specific fixed-coefficient, minimum-layer conjecture is ours. Reference [2] optimizes the lower-order coefficient in a related one-dimensional setting; [3] studies fourth-order dispersion in periodic structures. We found no resolution of the above question as of 17 December 2026 UTC.

Our partial results for review are attached. Let $f$ be periodic of mean zero with $f''=(1-w)/\delta$, and let brackets denote a cell mean. Then [1, Remark 13.5] gives
$$
 F=48\langle(f')^2\rangle,\qquad
 J=48^2\langle(4-\delta f'')f^2\rangle,\qquad
 r_2=2r_1^2-\delta^2J/48^2.
$$
Thus one minimizes $J$. On each width $h$, the integral of $(f')^2$ is at least $h^3/12$, giving $F\ge1/m^2$. Equal widths give equality; deforming continuously to a single bilayer gives every intermediate $F$ up to 1. The minimum-count feasible set is compact since a zero width would reduce the count.

We obtain $J\ge(24/5)F^2$ for every stack, with equality precisely for equal widths. This settles every $F=1/n^2$. For $1/4\le F\le1$ the optimum has two heavy widths $1/4$ and two light widths $(1\pm\sqrt{(4F-1)/3})/4$, compressing to a bilayer at 1. These cases are excluded from the question.

### What has been tried

Comparing each monotone arc of $f$ to the fastest traversal allowed by $|f''|\le1$ gives a positive gap above $(24/5)F^2$ away from repetitions, but does not identify an optimizer. Expanding the transfer trace by alternating random samples of the two phases solves the four-layer range. With three or more pairs a new triple-alternation term is strictly positive and the same estimate loses sharpness. We also tried exact rational stacks and local constrained optimization with extra pairs. Neither a finite grid nor a local minimum controls arbitrary refinements.

### Why it matters

The long-wave speed and first dispersive correction are prescribed. The question asks whether adding interfaces can still improve the next correction, or whether a design with the fewest interfaces always suffices.

### How an answer can be checked

For a proof, control every finite stack, with no common upper bound on $m$. For a disproof, give one admissible longer stack and prove that its $J$ is strictly below that of **every** $2N$-layer competitor at the same parameters. A comparison to a numerical optimum is insufficient. For fixed counts the constraints and objective are polynomial in widths at fixed contrast. The attached programs verify rational inputs three ways and can certify strict separation by rational interval subdivision. The notes show why a rational witness would suffice for a disproof, though the search could be very expensive. Analytic arguments need expert review or formal proof.

### Sources

1. L. Lóczi and D. I. Ketcheson, [An arbitrary-order effective medium equation for the one-dimensional linear wave equation with periodic coefficients](https://arxiv.org/pdf/2612.25594v1), preprint, December 2026, §6, Proposition 13.3 and Remark 13.5.
2. C. Conca, J. San Martín, L. Smaranda and M. Vanninathan, [Optimal bounds on dispersion coefficient in one-dimensional periodic media](https://doi.org/10.1142/S0218202509003930), Math. Models Methods Appl. Sci. 19 (2009), 1743–1764.
3. G. Allaire and T. Yamada, [Optimization of dispersive coefficients in the homogenization of the wave equation in periodic structures](https://doi.org/10.1007/s00211-018-0972-4), Numer. Math. 140 (2018), 265–326, [author manuscript](https://hal.science/hal-01341082v1).
