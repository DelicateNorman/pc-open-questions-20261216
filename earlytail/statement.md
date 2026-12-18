# How much affinity is needed for negative first-passage skewness in a periodic molecular motor?

### Origin

Newly posed from my own research

### Field

Stochastic thermodynamics — molecular motors and current first-passage statistics

### Statement

A cell is a finite connected simple undirected graph with distinct terminals $a,b$. Give each edge two finite strictly positive jump rates $k_{xy},k_{yx}$. Require positive weights $\pi_x$ with
$$
 \pi_x k_{xy}=\pi_y k_{yx},\qquad
 A=\log(\pi_b/\pi_a)>0.
$$
Thus each internal cycle has zero affinity, and every route through the cell has the same net forward affinity $A$, in units with $k_B=1$.

Make a line of identical copies indexed by $j\in\mathbb Z$. Identify $b$ of copy $j$ with $a$ of copy $j+1$ and make no other identifications. Write $g_j$ for $a$ of copy $j$. The continuous-time walker at a gate can take all outgoing jumps from the two incident cells at their given rates. The detailed balance condition is on the cut cell; a positive affinity drives motion along the line.

Start at $g_0$. Let $T$ be the first hitting time of $g_1$, allowing arbitrarily many backward steps. What is the exact value of
$$
 A_*=\inf\{A:\ \mathbb E[(T-\mathbb ET)^3]<0\}
$$
over all such cells and rates, without a bound on cell size? This is the sign of the ordinary skewness. It is the same for passage to $g_m$ for any positive integer $m$ by regeneration. We ask for the infimum, without assuming attainment or monotonicity in affinity.

### Best known result

Faggionato and Silvestri [1] study regeneration and fluctuation symmetry on these periodic graphs. Wampler and Barato [2] find that more general networks can violate positive single-ring skewness bounds. This does not establish how much drive permits **negative** skewness when internal routes have no independent affinity. We did not find this threshold in the literature.

We submit for review
$$
 2\operatorname{arsinh}\sqrt{\frac{3}{2\sqrt{13}-7}}
 \ \le\ A_*\ <\ 17.079 .
$$
The lower endpoint is about $4.074608$. A single simple route from $a$ to $b$ cannot give negative skewness, even with reversible side branches. A path in parallel with one direct edge already suffices. The upper certificate uses 100 path edges, rational rates and $A=100\log(1000/843)$.

### What has been tried

Let $W$ be the time to the first of $g_{-1},g_1$ visited. By path reversal the direction is independent of $W$. Write $X=W/\mathbb EW$, $v=\operatorname{Var}(X)$, $u=\mathbb E(X-1)^3$, $c=\coth(A/2)$, $B=c^2-1$. Summing over the number of gate steps to reach $+1$ gives
$$
 \frac{\mathbb E[(T-\mathbb ET)^3]}{(\mathbb ET)^3}
 =\frac{u+3Bv+B(3B+2)}{c^2}.
$$
The moment bound $u\ge v^2-v$ gives the lower endpoint above. It is sharp for unrestricted independent waiting times, but a prescribed waiting law need not come from a reversible cell at that affinity. We optimized path delays and checked rounded examples with both a killed walk and a tilted determinant.

For comparison, in the bare path subclass we also submit an argument for the homogeneous lower envelopes for all standardized cumulants of integer order at least three. It uses the translated polynomial constraints of [3] and is separate from the threshold bounds. The additional direct edge changes the polynomial to a rational function.

### Why it matters

In a motor with parallel routes a fast shortcut can create an early tail in the distribution of delivery times. The threshold would quantify the least driving needed to reverse the skewness without a second source of dissipation.

### How an answer can be checked

Give a bound excluding negative skewness below the proposed value for every finite cell, and a family approaching it with strictly negative third cumulant. Finite examples can be checked by solving for the first three exit moments on two copies with absorbing outer gates, then applying the identity above. The materials include a rational checker for the shortcut class. Optimizing within this class alone needs a proof of global optimality.

### Sources

1. A. Faggionato and V. Silvestri, [Random walks on quasi one dimensional lattices: large deviations and fluctuation theorems](https://arxiv.org/pdf/1401.2256v2), §§2–3, Theorem 4 and Eqs. (81)–(82).
2. T. Wampler and A. C. Barato, [Skewness and Kurtosis in Stochastic Thermodynamics](https://arxiv.org/pdf/2110.14540v1), §§4–5. The lower bounds intended in the text are distinct from the reversed inequality signs in Eqs. (20)–(21) of this preprint.
3. S. Petkov, [A sharp lower bound for entropy first-passage skewness in a three-state Markov ring](https://hexagonmath.org/pdf/2611.00566v1), Theorem 1, Proposition 11 and Remark 12.
4. [Public four-state proof proposal](https://github.com/the-omega-institute/trureturing/issues/35280) for the single-ring skewness question, including a polynomial perturbation and a fast-block construction.
5. A. Raghu and I. Neri, [Thermodynamic bounds and symmetries in first-passage problems of fluctuating currents](https://arxiv.org/pdf/2507.03752v6), for related thermodynamic bounds with two thresholds.
