# Can the infinite blue-cluster densities differ by overlap sign in a finite-dimensional Edwards–Anderson spin glass?

### Field

Statistical physics — spin glasses and dependent percolation

### Statement

Resolve Yan Ru Pei's Hypothesis 6.5 [1] on persistent density imbalance, following the percolation picture of Machta, Newman and Stein [3].

Fix a positive integer $d$ and a finite inverse temperature $\beta>0$. On the nearest-neighbor torus $(\mathbb Z/L\mathbb Z)^d$, $L\ge3$, assign independent fair signs $J_e$ to the edges. Conditional on the couplings, draw two independent spin configurations $\sigma,\tau$ from the same normalized zero-field Ising law
$$
 \mu_{L,J,\beta}(\sigma)=Z_{L,J,\beta}^{-1}
 \exp\!\left(\beta\sum_{e=xy} J_e\sigma_x\sigma_y\right),
 \qquad \sigma_x\in\{-1,+1\}.
$$
Given the couplings and replicas, independently open a blue bond on each edge satisfied by both replicas ($J_e\sigma_x\sigma_y=J_e\tau_x\tau_y=1$) with probability $1-e^{-4\beta}$. No other bonds are blue. This is the blue part of the Chayes–Machta–Redner representation. Each connected blue cluster has a constant overlap sign $q_x=\sigma_x\tau_x$.

Let $\nu$ be any subsequential local limit of the joint laws of $(J,\sigma,\tau,\text{blue bonds})$ as $L\to\infty$, i.e. convergence of all finite-window marginals. In this infinite-volume law let $C_b(x)$ be the blue cluster of $x$, $\Lambda_R=[-R,R]^d\cap\mathbb Z^d$, and for $s=\pm1$ set
$$
 D_s=\lim_{R\to\infty}\frac{1}{|\Lambda_R|}
 \sum_{x\in\Lambda_R}{\bf1}\{q_x=s,\ |C_b(x)|=\infty\}.
$$
These limits exist almost surely by stationarity and the ergodic theorem. Count **all** sites in infinite blue clusters of the specified sign.

**Do there exist $d,\beta$ and such a periodic joint limit $\nu$ with**
$$
 \mathbb E_\nu[(D_+-D_-)^2]>0\ ?
$$
This allows either sector density to be zero. Flipping one replica gives equality of the mean densities, which does not decide the question.

### Best known result

Pei [1, Theorems 1.1 and 1.2] proves coexistence of infinite blue clusters of both signs in sufficiently high dimension in a specified regime and at explicit temperatures for $7\le d\le12$. This can hold with **equal** densities. Proposition 5.1 and Corollary 5.4 imply equality almost surely whenever $\cosh(2\beta)^{2d-1}<3$. Pei [4] bounds the number of infinite blue clusters by two for $d\ge2$ in this setting. A later preprint [2, Theorem 1] establishes equivalence of the desired imbalance with $\mathbb E_\nu Q^2>0$, where $Q$ is the spatial average of $q_x$ over the same cubes. It explicitly leaves positive-temperature ordering open.

We submit a further exclusion for review: for these symmetric unit couplings, every such limit has equal densities almost surely when
$$
 (2d-1)\beta^2\le309/500.
$$
This extends the sufficient range in [1, Proposition 5.1] for each $d\ge3$. It follows from an exponentially weighted bound on the sum of disorder-averaged squared correlations. We retain a denominator in the vertex deletion argument of [1] by projecting onto functions linear in the deleted coupling signs. A rational certificate bounds the resulting recursion. This gives no implication of ordering beyond the exclusion range.

### Why it matters

Two large clusters can appear before spin-glass order sets in. Persistent imbalance would imply distinct spin-flip-related Gibbs states and a cusp of the replica-coupling pressure [1]. It would also identify ordinary overlap order for this sign-disordered lattice model [2].

### How an answer can be checked

A positive answer needs one fixed dimension, one fixed positive temperature and one admissible limit. By [2] it suffices to prove a positive second moment for the spatial overlap there. For instance, one could bound the mean squared overlap of arbitrarily large fixed windows away from zero after taking a common torus subsequence to infinity. A negative answer must cover every such choice. Unequal sizes of the two largest finite clusters alone do not imply a difference of infinite-cluster densities. A full argument needs expert review; the linked program checks the high-temperature certificate.

### Sources

1. Y. R. Pei, [Towards the spin-glass transition in finite dimensions via blue percolation](https://arxiv.org/pdf/2609.22301v2), September 2026, §1.1, §5, Proposition 6.1, Corollary 6.4 and **Hypothesis 6.5**, p. 59.
2. Y. R. Pei, [Blue-Cluster Density Imbalance Characterizes Overlap Order in the Edwards–Anderson Spin Glass](https://doi.org/10.5281/zenodo.24455534), November 22, 2026, abstract and Theorem 1.
3. J. Machta, C. M. Newman and D. L. Stein, [A Percolation-Theoretic Approach to Spin Glass Phase Transitions](https://arxiv.org/pdf/0805.0794v1), 2008, especially the discussion of finite-dimensional simulations.
4. Y. R. Pei, [At Most Two Infinite Blue Clusters in the CMR Representation of the Edwards–Anderson Spin Glass](https://arxiv.org/pdf/2605.17338v2), July 2026, Theorem 1.9.
