# Why fixed-width side adjustments alone cannot give a linear effect

On the tile grid of [the construction](seams.md) allow more flexibility. Fix integers $w\ge1$, $k\ge 2w+3$ independent of the number of tiles. A profile along a side has integer displacements $s_1,\ldots,s_k\in[-w,w]$ with the first and last $w+1$ entries zero. Require zero sum to keep the area of each tile. This margin again keeps modified sites from distinct sides nonadjacent. Preselect any tile permutation independently of the disorder. The profiles and all within-tile orders may depend on the entire sample. Each tile still occupies one label interval.

We claim that for $0<\delta<1$ the limsup gain of **any** such procedure, measured against $C_{km}$ as $m\to\infty$, is at most $w\delta^2/(1-\delta)$. This is uniform in the fixed $k$ after taking the limit. Combined with [the lower construction](seams.md) for $w=1$ it gives quadratic order for the best gain in that class as $\delta\downarrow0$. We do not impose these restrictions in the open question.

## Switching estimate

Suppose $Y_1,\ldots,Y_k$ are independent with zero mean and common variance $\sigma^2$. Maximize
$$
 \sum_{i=1}^k Y_i z_i - c\sum_{i=1}^{k+1}|z_i-z_{i-1}|
$$
over binary choices with $z_0=z_{k+1}=0$, $c>0$, knowing the entire sequence. The expected maximum is at most $k\sigma^2/(4c)$.

Indeed, let $U_i,V_i$ be the two best scores through time $i$ ending at 0 and 1 before the final return, initialized with $U_0=0,V_0=-c$ (this produces the correct first update). Write $D_i=V_i-U_i$. Then
$$
 U_i=U_{i-1}+(D_{i-1}-c)_+,\qquad
 D_i=Y_i+\operatorname{clip}(D_{i-1},-c,c).
$$
Here positive part is denoted by subscript $+$ and clipping projects onto the interval. The final optimum is $U_k+(D_k-c)_+$. With $\Phi(x)=(x+c)^2$,
$$
 \Phi(x)-\Phi(\operatorname{clip}(x,-c,c))\ge4c(x-c)_+ .
$$
Adding the fresh increment after clipping increases the expectation of $\Phi$ by $\sigma^2$. Sum these relations from the initial potential zero through the final clipping (no last increment). Since the final potential is nonnegative, the claimed bound follows.

## Apply to every displacement layer

Relative to the straight side, the saving on normal edges is a sum of incremental savings for displacements $0\to1,\ldots,w-1\to w$ and the corresponding negative steps. For a step from $j-1$ to $j$ use
$$
 Y_i=\delta(\xi_{i,j-1}-\xi_{i,j}),\qquad z_i={\bf1}_{s_i\ge j},
$$
where $\xi_{i,j}$ is the sign on the normal edge at position $i$, offset $j$. For a negative step reflect the indices. In each layer $Y_i$ are independent across positions with variance $2\delta^2$. The number of extra crossing edges is exactly the total variation of $s$, which is the sum of the binary variations over all $2w$ layers, even at jumps across zero. Each such edge costs at least $c=1-\delta$ in weight.

Relax the coupling between layers, margins and area constraint, keeping zero exterior endpoints. The sample saving is bounded above by the sum of the $2w$ binary optima. These need not be independent. Thus the expected saving is at most $kw\delta^2/(1-\delta)$ and the expected crossing weight at least $k(1-w\delta^2/(1-\delta))$.

The layout factor on each such edge is at least $k(\sqrt d-1)$ at tile separation $d$. If the last weight bound is negative the claim is trivial. Otherwise summing gives a lower bound on expected cost of
$$
 k^2(1-w\delta^2/(1-\delta))(C_m-2m^2)
$$
because the tile order is fixed in advance and has clean cost at least $C_m$. Conditioning on an independent random choice of tile order gives the same estimate. Use $k^2 C_m/C_{km}\to1$ to conclude. Growing displacement width as disorder vanishes, or selecting the tile order from the same disorder, falls outside this quadratic estimate.
