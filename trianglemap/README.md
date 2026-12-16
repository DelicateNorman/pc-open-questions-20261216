# Two-step ergodicity and momentum regularity

[Problem](statement.md) · [Roughness bounds for invariant functions](roughness.md) · [Research excerpts](trace.jsonl)

The question is the ergodicity assertion of Degli Esposti's Conjecture 2. Our results for review restrict possible invariant functions. They do not prove ergodicity for a particular irrational kick, establish subdiffusion, or require a claimed growth law for the variance.

Two distinctions:

- For rational $\alpha=a/b$, $e^{2\pi i b p}$ is invariant, even for one step. The restriction to irrational $\alpha$ matters.
- For any $0<\alpha<1$, take $p=-\alpha/2\bmod 1$ and $1/2-\alpha/2<q<1/2$. The next momentum is $\alpha/2$ and the position increases by $\alpha/2$, reversing the sign of the kick. Step two returns to the start. These period-two points on a segment have zero area, so they do not settle the question.

## Reproduction

Use Python 3.12.3, standard library only, assertions enabled:

~~~sh
python3 -B verify.py
python3 -B sweep.py
python3 -B controls.py
~~~

The programs concern the two events $E_n,F_n$ of [§2](roughness.md). They compute four areas in the order neither, backward failure only, forward failure only, both. A failure means a disagreement of **symbols**, even in a degenerate case where the kicks agree modulo one. Neither program treats the dynamics as random or samples a finite grid to estimate a limit.

[verify.py](verify.py) starts at $T^{-n}z$ with coordinates $(q,p)$. At time $r$ from this start the position is $q+rp+\alpha W_r$ modulo one. Starting with $W_0=S_0=0$, set $S_{r+1}=S_r+\theta_r$ and $W_{r+1}=W_r+S_{r+1}$. Clip the initial square by each half-period strip and the end portion of that strip of width $\min(r,2n-r)h/n$, for $0\le r<2n$. This records both failure events. Add the polygon areas by determinants and verify the unit mass, marginal and joint bounds. Endpoints of cuts do not affect areas. Computations use fractions and the ordered quadratic field $\mathbb Q(\sqrt2)$.

## Independent slice integral

[sweep.py](sweep.py) uses terminal coordinates $z=(q,p)$ instead. The possible walls have
$$
 q=d-kp\bmod 1,\qquad
 d\in\{0,1/2\}-\alpha W-\{0,(n-|k|)h/n\},
 \quad 1-n\le k\le n-1 .
$$
Here $W$ ranges from $-k(k+1)/2$ to $k(k+1)/2$ by twos. For $k\ge0$ this follows from the forward formula. For $k=-i$ the inverse shear gives
$$
 q_{-i}=q-ip+\alpha\sum_{s=1}^{i-1}(i-s)\theta(q_{-s})\pmod 1 ,
$$
explaining the shorter sum on this side. The walls include $q=0$. Listing all potential walls may include redundant ones, which only subdivide regions. Between successive crossing heights in $p$ the walls stay in the same order, each width is affine and all symbolic tests are constant inside each band. The code evaluates the actual words of both unperturbed and perturbed trajectories there and checks the predicted final displacement whenever they match. Midpoint integration is exact for those affine widths.

For rational parameters let $t=h/n$ and $Q$ be the product of $\operatorname{lcm}(1,\ldots,2n-2)$ and the common denominator of $1/2,t,\alpha$. All crossing heights are multiples of $1/Q$, since two slopes differ by at most $2n-2$. Thus all midpoint probes can be run with integers at denominator $4Q$.

## Why interpolation at an irrational kick is exact

Keep $t$ rational and write
$$
 P=\operatorname{lcm}(2,\operatorname{den}(t))\operatorname{lcm}(1,\ldots,2n-2),\quad
 H=2n(n-1)P,\qquad \alpha_*=\sqrt2-1.
$$
As $\alpha$ varies, candidate crossing heights have affine lifts $(d_1-d_2+j)/(k_1-k_2)$, $j$ integer, using the unreduced intercepts. After multiplying by $P$, a difference between two crossing heights, or between a crossing height and 0 or 1, is $A+B\alpha$ with integers $A,B$ and $|B|\le H$. This also covers order changes of parallel walls (compare intercepts modulo integers). Indeed $|W|\le n(n-1)/2$, each slope difference used as a divisor is a nonzero integer, and it divides the lcm in $P$.

Apart from identical ties, $|A+B\alpha_*|\ge1/(1+3H)$: if the absolute value is below one, multiply by its algebraic conjugate of absolute value at most $1+2\sqrt2 H$ and use the nonzero integer norm. With $S=10^{16}$ the code checks $2H(1+3H)<S$. No such comparison changes sign within $2/S$ of $\alpha_*$. There are only finitely many relevant lifts in this parameter interval. Wall order and the labels of open cells are therefore stable: a sign or failure label could change only by meeting one of the listed walls, and a nonempty band cannot collapse without a crossing-order change.

Each strip between successive crossing heights has affine height in $\alpha$ and affine width at its moving midpoint. Each area sum is therefore quadratic at most. The code evaluates at $\lfloor S\alpha_*\rfloor/S$ and the next two grid points, then substitutes $\alpha_*$ into the interpolating polynomial. It compares both field coefficients of the resulting areas with the polygon calculation.

All four entries agreed for five rational controls and two quadratic cases. For $\alpha=\sqrt2-1$, the joint areas are
$$
 \mu(E_2\cap F_2)=3/16384\quad(h=1/128),\qquad
 \mu(E_4\cap F_4)=-105914933/8847360+(3251/384)\sqrt2\quad(h=1/96).
$$
[controls.py](controls.py) tests $h=1/2$, rational Fourier obstructions and six incorrect tables, including a product-of-marginals assumption, exchanged directions and a transfer of $10^{-30}$ between bins.

## Status and attribution

On 16 December 2026 we checked the Commons collections, GitHub proposals, arXiv, OpenAlex including citing records, and DataCite. The similarly named continued-fraction triangle maps and billiard flows on actual triangles are different systems. We found no resolution for every irrational parameter. These searches need not cover all work.

The conjecture is due to Mirko Degli Esposti. Commons proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, code, checks and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
