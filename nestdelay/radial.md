# Controlling every word, and the spin-path cutoff

Put $R_j=(\mathbf J_j^2+1/4)^{1/2}$ for the left prefix, with eigenvalue $s+1/2$ in spin $s$. The $R_j$ commute: a smaller prefix Casimir commutes with every component of a larger prefix. Both $J_j^+J_j^-$ and $J_j^-J_j^+$ are at most $R_j^2$, by completing the square in $J_j^z$.

If $A$ is a product of lowering operators with indices $j_1,\ldots,j_k$ then
$$
 A^\dagger A\le \prod_r R_{j_r}^2,\qquad AA^\dagger\le\prod_r R_{j_r}^2 .
$$
For the first assertion order the lowering word with its smallest prefix leftmost (the lowerings commute). Replace its squared action by the Casimir bound, which commutes past the remaining factors. Iterate. For the second assertion use the same argument on the raising word. This order avoids pushing a large-prefix Casimir through smaller-prefix components, which would be invalid.

With $W=\sum_{j=1}^m R_j^2$, every order-$k$ part of the extended folded metric is thus bounded as a positive operator on matrices by
$$
 \frac{\delta^k}{k!}(\mathcal L_W+\mathcal R_W)^k
$$
where the operations denote left and right multiplication. Indeed these two actions commute and the tensor product of positive operators preserves separate order. The additional last prefix on the right can only enlarge the majorant. This comparison is for the **uncentered** lists in [fold.md](fold.md).

## Trace law of the radial paths

In the joint spectral law under normalized trace, $r_j=2R_j$ starts at $r_0=1$ and moves from $r$ to $r\pm1$ with probabilities $(r\pm1)/(2r)$. This follows by tensoring a spin-$s$ irrep with spin $1/2$: the two dimensions are $r\pm1$, and an earlier path just fixes a multiplicity label. The downward move from one has zero probability. In particular $r_j^2$ is a nonnegative submartingale with expectation $1+3j$.

We use that the linearly interpolated process $r_{\lfloor mt\rfloor}^2/m$ converges in distribution in continuous paths to $|B(t)|^2$. Here are details. Joint moments at finitely many times converge by [the Pauli expansion](gaussian.md) and $r_j^2=4\mathbf J_j^2+1$. The limits determine the finite-dimensional distributions because the Gaussian squares have an exponential moment near zero; the same applies to positive linear combinations. For tightness the discrete increment fourth moment obeys
$$
 \tau_m\big[(r_j^2-r_i^2)^4\big]\le C m^2(j-i)^2\quad (0\le i\le j\le m).
$$
Indeed write the difference of Casimirs as a sum of squares of block components and twice their products with prefix components. The Schatten 8-norm of any single component on $b$ sites is $O(\sqrt b)$ by the independent-sign eighth moment. Apply Hölder and the triangle inequality. After normalization the fourth moment is bounded by $C|t-u|^2$ at mesh times and also for the interpolation: within a mesh interval use the fourth power of the fractional length, and otherwise split at the first and last interior mesh points. The fourth-moment tightness criterion gives the assertion.

## Mixed moments with a cutoff

Choose $K>0$ a continuity point of the law of $\sup_{0\le t\le1}|B(t)|$. Define $E_m$ to project onto paths with $\max_{j\le m} r_j\le K\sqrt m$ (including $j=0$ for convenience). In mixed normalized trace moments of any fixed words of the type used in [gaussian.md](gaussian.md), one may insert finitely many copies of $E_m$ at any positions. In the limit insert $1_{\{\sup|B|\le K\}}$.

To justify this, first use only the times of a fixed finite dyadic grid (rounded down), including 1. The grid projection dominates the full cutoff. The $p$th power of their Schatten $p$ distance is exactly the difference of their trace probabilities. By path convergence its limsup tends to zero as the grid is refined. For the fixed grid approximate its indicator in any specified finite $L^p$ by a polynomial in the squared radial values of the grid. This density follows by the same dual Laplace argument using exponential moments near zero. For even $p$ the approximation error transfers to the discrete grid by convergence in distribution of the commuting radial values, zero Gaussian probability of a boundary hit at a positive grid time, and uniform integrability of polynomial growth by the higher moment bounds. Noncommutative Hölder now controls replacements in a fixed trace product, since the cutoff is a contraction and all other fixed polynomial factors have uniformly bounded finite norms. For fixed-order sums over time indices the bounds are uniform in these indices after the normalizations of [gaussian.md](gaussian.md). One can take $p$ arbitrarily large before making the approximations. This proof uses no commutation of a cutoff with a general polynomial vector.
