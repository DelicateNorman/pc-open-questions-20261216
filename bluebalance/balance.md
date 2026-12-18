# From the star to exact balance

**Claim submitted for review.** Let $G$ be a finite simple graph with maximum degree bounded by $\Delta\ge2$, zero field and independent symmetric unit bonds. If $(\Delta-1)\beta^2\le309/500$, then for $\lambda=2001/2000$
$$
 \sup_x\sum_y\lambda^{\operatorname{dist}_G(x,y)}\,\mathbb E_J\langle\sigma_x\sigma_y\rangle_{G,J}^2
 \le 1+\frac{\lambda(\cosh(2\beta)^\Delta-1)}{2(1-999\lambda/1000)} .
$$
The right side is bounded independently of $\Delta$, since $\cosh(2\beta)^\Delta\le\exp(2\Delta\beta^2)\le\exp(4\cdot309/500)$. Work one connected component at a time, ignoring zero correlations across components.

Use the [star bound](star.md) and the odd-set recursion of Pei [1, Proposition 5.1]. For $H=G-X$ with $X$ nonempty take an odd subset $S$ of the remaining vertices such that every member has a neighbor in $X$. Use distances in the original graph, and set
$$
 R_H(S)=\sum_{v\in H}\lambda^{\operatorname{dist}_G(v,S)}
 c_H(S\triangle\{v\}).
$$
For any $u\in S$ the term $v=u$ is at most one. For each other $v$ use the star estimate with $B=(S\setminus\{u\})\triangle\{v\}$. Its degree condition holds because $u$ lost at least one neighbor. Each new set $S'=(S\setminus\{u\})\triangle\partial A$ is odd, and every member has a neighbor in $X\cup\{u\}$. Also $\operatorname{dist}_G(v,S)\le1+\operatorname{dist}_G(v,S')$ since each new point is a neighbor of $u$.

So $R_H(S)\le1+\lambda\sum_A w(A)R_{H-u}(S')$. Induction in the number of vertices gives $R_H(S)\le1/(1-999\lambda/1000)$. At the original source $x$ use the old star bound for the first step with $S=\{x\}$, retaining the factor $\lambda$ but allowing all $\Delta$ edges. This gives the displayed claim.

On nearest-neighbor tori of side $L\ge3$, take $\Delta=2d$. With the notation of the [problem](statement.md), conditional independence of the finite replicas gives $\mathbb E[q_0 q_y]=\mathbb E_J\langle\sigma_0\sigma_y\rangle^2\ge0$. For fixed sites this passes to every local subsequential limit; distances stabilize in each fixed box. Thus the entire exponentially weighted row is bounded by taking increasing finite sums. For any cube $\Lambda$, stationarity gives the second moment of its mean overlap at most the unweighted row bound divided by $|\Lambda|$. Hence $Q=0$ almost surely by the mean ergodic theorem. Now [1, Corollary 6.4] or [2, Theorem 1] gives $D_+=D_-$ almost surely. This argument does not take local limits of infinite-cluster indicators or assume conditional replica independence in the limit.

**Comparison with [1, Proposition 5.1].** For $\Delta=2d$, $d\ge3$, at our endpoint the earlier sufficient condition $\cosh(2\beta)^{2d-1}<3$ is not met. Indeed $j\log\cosh(2\sqrt{(309/500)/j})$ increases in $j$ since $\log\cosh u/u^2$ decreases for $u>0$ (differentiate, using $\tanh u>u\operatorname{sech}^2 u$). At $j=5$, even the lower approximation $1+u^2/2+u^4/24$ to $\cosh u$ has fifth power above $3$. This is a comparison of two sufficient tests, with no assertion of a transition at either endpoint.
