# A lower bound of order $q^2$ for the mean advantage

We submit this proof for review. Use the [square formulation](statement.md). Put $h=\sqrt q$, $x=mh$, and $\delta=10^{-8}$. For every $0<h\le10^{-9}$ and integer $m$ with $x\ge1000$, we claim
$$
 \frac{\mathbb E(U_m-M_m)}{2m}
 \ \ge\ \frac{\delta^5}{52\cdot32\cdot768}\,q^2 .
$$
The constants are deliberately conservative. We give the finite argument so the order of limits is unambiguous. It uses neither simulation nor the leading-order throughput theorem.

A local obstruction by itself does not force a gain on a globally optimal path. We allow selected local moves independently, then compare the optimum with one switch off and on, averaging over the states of all the other switches. In particular we never add gains computed on incompatible optimal paths.

## A move with two different values

Partition each axis into consecutive groups of $L=\lfloor\delta/h\rfloor\ge10$ vertices starting at zero; discard a short final group. The products of full groups give vertex-disjoint boxes. The interior data of a box are the marks of all edges with **both endpoints** in that box, including edges along its sides. Edges linking boxes are left as they are.

Use local coordinates $0,\ldots,L-1$ on each axis. A special box has exactly the following four marked edges, all pointing north:
$$
 (i+1,a),\ (i+1,b),\ (i,c),\ (i,d)
 \quad\text{(tails)},\qquad
 0\le i\le L-2,\quad 0\le a<b<c<d\le L-2.
$$
There are $N=(L-1)\binom{L-1}{4}$ disjoint choices of the internal data. A monotone traversal can take the first pair or the last pair but cannot combine them: it would have to go west or south. From southwest to northeast the monotone maximum is two. A walk can take the first pair, go one step west at height $b+1\le c$, then take the last pair, for score three. This extends the local bottleneck idea of [1, §6.1] to a family with five free coordinates.

Give every box an independent Bernoulli switch of parameter $t$, independent of the marks. Keep all ordinary east and north steps and add one optional directed shortcut from the southwest to the northeast corner, worth three, in each special box whose switch is on. Call the maximum score $W$ and its expectation $f(t)$. All these paths are monotone at their visited vertices. Replacing shortcuts by the specified walks realizes their scores in the original unrestricted problem. Thus
$$
 f(0)=\mathbb E M_m,\qquad f(1)\le\mathbb E U_m .
$$

## One-switch comparison

Say a box is **available** if its internal data are empty and some augmented optimum visits its southwest corner and then its northeast corner. Write $A$ for the number of available boxes. For an empty box its own switch has no effect. Fix the data outside a box and all other switches. Suppose the box is available when empty, with optimal score $w$. Change only its internal data to any of the $N$ choices.

* With this switch off the new optimum is $w+2$. The corner-to-corner segment can be rerouted through two marks. Conversely, every path in the new graph was possible before, and can take at most two of the four new marks by monotonicity. Other shortcuts are unchanged.
* With it on the optimum is at least $w+3$ by replacing that segment by the shortcut.

In all environments switching on cannot decrease the optimum. The conditional probability of each special choice divided by that of empty data is exactly $(q/(1-q))^4$, since no other internal marks are allowed. Differentiating the finite product of switch probabilities gives
$$
 f'(t)=\sum_B \mathbb E_t[W(B\text{ on})-W(B\text{ off})]
 \ \ge\ N\left(\frac q{1-q}\right)^4\mathbb E_t A .
$$
Indeed, one may assign separate parameters, take each partial derivative by conditioning on all other switches, then restrict to equal parameters. The comparison uses the **empty** environment to decide availability, before inserting any marks. The probabilities of emptiness are already included in $\mathbb E_t A$.

## Many available boxes, uniformly in the switches

On an optimal augmented path list its positive actions in order: marked ordinary steps and used shortcuts. Let their number be $k$. A step has value one and a shortcut three, so $k\ge M_m/3$. For each action pick one **anchor**, its own marked edge for a step or the first listed mark of the special box for a shortcut. These are distinct marked edges. Each tail is coordinatewise between the start and end of the corresponding action, so the tails form a weakly increasing sequence in both coordinates. An anchor cannot be counted separately as an ordinary step on that same path: the shortcut goes from the minimum to the maximum vertex of its box.

Call the gap between two consecutive anchors long if the increments of **both** coordinates are at least $4L$, and short otherwise. A long gap leaves at least $2L$ in each coordinate between the end of the first action and the start of the second. Indeed an action spans at most $L-1$ in each coordinate. The intervening closed rectangle contains an entire grid box: in each interval start at the first multiple of $L$ at or above the lower endpoint.

The rectangle has no internal marked edge, since otherwise one could go monotonically through it in place of the score-zero segment, improving the optimum. Rerouting through the selected box corners is therefore optimal. Boxes selected in different gaps are distinct: the rectangles are ordered coordinatewise, with at most an endpoint in common. Thus each long gap gives an available box.

We prove two events have joint probability at least $1/2$, depending on the marks alone.

**1. $M_m\ge x/2$.** Take $J=\lfloor m/K\rfloor$ diagonal squares of side $K=\lceil1/h\rceil$ in steps, meeting successively only at corners. Then $0.99x\le J\le x$ since $J\ge x/(1+h)-1$. Each square contains at least $K^2$ edges and has probability at least $1-\exp(-qK^2)\ge1-e^{-1}>3/5$ of a mark. These events are independent. A monotone path can visit a marked edge in each successful square. The count has variance at most $x/4$ and mean exceeding $x/2+0.09x$. Chebyshev gives failure probability at most $1/(4\cdot0.09^2 x)<1/4$.

**2. Every sequence of $k\ge x/6$ distinct marked edges with coordinatewise ordered tails has fewer than half its $k-1$ gaps short.** We bound the probability of its complement by counting. Weight each increment $(u,v)$ by $r^{u+v}$, $r=e^{-h/8}$. The total displacement in both coordinates together is at most $2m$, so removing weights costs at most $e^{x/4}$. Distinct edges give probability $q^k$. Start with at most $2(m+1)^2$ possible edges. For each next edge there are at most two orientations per tail. Thus the weighted sums per transition including the mark probability are bounded by
$$
 B=\frac{2q}{(1-r)^2}\le512,\qquad
 S=\frac{4q(4L+1)}{1-r}\le320\delta
$$
for arbitrary and short transitions respectively. In the second estimate, sum over the choice of small coordinate, at most $4L+1$ values for it, and the geometric series for the other one. We used $1-r\ge h/16$ and $hL\le\delta$. Dropping the distinctness restriction only in summing weights is safe: the common factor $q^k$ was assigned to distinct sequences first.

Summing over at most $2^{k-1}$ designations of short positions, the contribution of sequences with at least half short is bounded by
$$
 2q(m+1)^2 e^{x/4}\big(2\sqrt{512\cdot320\delta}\big)^{k-1}
 \ \le\ 8x^2 e^{x/4}10^{-(k-1)}.
$$
Here the smaller transition bound is used on at least half of the positions. Summing from $\lceil x/6\rceil$ up gives at most $90 x^2 e^{-x/12}<1/4$, using $10>e^2$ and monotonic decrease of the last expression for $x\ge1000$.

On the intersection, every optimal path for every switch setting has $k\ge x/6$ and gives at least $(k-1)/2\ge x/13$ available boxes. Therefore $\mathbb E_t A\ge x/26$ for every $t$.

## Conclusion

Since $L\ge10$, $N\ge L^5/768$ (each of the five factors in the numerator is at least $L/2$). Also $L\ge\delta/(2h)$. Integrating gives
$$
 \frac{\mathbb E(U_m-M_m)}{2m}
 \ge\frac{f(1)-f(0)}{2m}
 \ge\frac{h L^5 q^4}{52\cdot768}
 \ge\frac{\delta^5 q^2}{52\cdot32\cdot768}.
$$
The bound survives $m\to\infty$ at each fixed sufficiently small $q$. It says nothing about a matching upper bound. The argument uses a subset of possible walks, not a classification of optimizers.

[1] Jianrui Zhang, [High-Density Oriented Percolation Flows and the Discrete Hammersley Process](https://arxiv.org/pdf/2612.20385v1), §§6.1 and 6.3.
