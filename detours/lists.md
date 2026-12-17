# Eliminating the unmarked steps

Here is an exact reformulation of the [finite problem](statement.md) and a count that illustrates the order-of-limits issue. All asymptotic claims on this page are for **fixed** $m$.

For a list of distinct marked edges in chosen order, with tails $s_j$ and heads $t_j$, define
$$
 d(u,v)=(u_1-v_1)_+ +(u_2-v_2)_+,\qquad
 b=\sum_{j=1}^{k-1}d(t_j,s_{j+1}).
$$
The unrestricted optimum is exactly the maximum of $k-b$, including zero for the empty list. Indeed, one can connect the listed edges inside the square with exactly these backward costs and go monotonically to the first tail and from the last head. Extra forward marks can only help. Conversely, removing loops does not lower a walk's score, because a loop has as many forward as backward steps. Record all forward marked edges of a simple optimum: no connecting segment can have fewer backward steps than the coordinate deficits. Similarly $M_m$ is the longest list with $b=0$.

Choose a maximizing list with the fewest edges. Across the gap after position $j$, deleting the prefix through $j$ saves all costs up to and including that gap. It must save **strictly less** than $j$, or a shorter list would do as well. Deleting the suffix starting at $j+1$ gives the analogous bound $k-j$. Thus each positive gap cost is strictly below $\min(j,k-j)$. In particular strict advantage requires at least four marked edges.

## The first nonzero coefficient

On a square with exactly four marks, strict advantage forces $k=4$ and a single unit of backward cost in the middle. Consider the case of a west step. The head of edge 2 lies on column $i+1$ and the tail of edge 3 on column $i$. Removing edge 2 alone must leave a cost of at least one between 1 and 3. Since heights are ordered, the head of edge 1 must also be on column $i+1$, forcing edge 2 to be vertical. Likewise removing 3 shows that 4 starts on column $i$ and 3 is vertical.

Conversely take these column and direction conditions, with weakly increasing heights along the traversal (each new tail at or above the previous head). The first two marks can be collected monotonically, as can the last two, but no cross-pair can be: one order loses a column and the reverse loses height. Thus $M_m=2$, $U_m=3$. There is no overcount. The two comparable pairs are intrinsic and each is ordered. Swapping their order would require dropping at least two units of height, from the head of 4 to the tail of 1. There is therefore just one maximizing four-edge order, even allowing a south instead of a west step.

There are $m$ column choices. Edges 1 and 4 can independently be horizontal or vertical. With $\ell$ vertical edges in total, distribute $m-\ell$ unused height units among the five gaps (including both ends). All horizontal positions are fixed by the columns and directions. Including the transposed case gives
$$
 H_m=2m\left[\binom{m+2}{4}+2\binom{m+1}{4}+\binom m4\right].
$$
Each such set contributes one to the gap, with probability $q^4(1-q)^{2m(m+1)-4}$. The remaining positive contributions require at least five marks and are bounded by $2m$ each, so
$$
 \mathbb E(U_m-M_m)=H_m q^4+O_m(q^5).
$$
This calculation does not imply a fourth-power law after taking $m\to\infty$: $H_m$ grows like $m^5/3$. See [the switching proof](lower.md) for a bound that survives that limit, and [quad.py](quad.py) for independent finite checks.
