# A polynomial criterion equivalent to the whole question

Fix $N$ and rescale the unit of time as in [the quadrupole bound](quadrupole.md). Write $X$ for the vector field, so in complex notation
$$
 Xz_j=i\overline{A_j},\qquad
 A_j=\sum_{k\ne j}\frac1{z_j-z_k}.
$$
Set $\Delta=\prod_{j<k}(z_j-z_k)$, $B=|\Delta|^2$. We work on the centered sphere of [the problem](statement.md), with normalized surface measure $\mu$. This is for labeled points; no quotient by rotations or permutations.

* Pair cancellation gives $\sum_j A_j=0$ and $\sum_j z_j A_j=\binom N2$, so the center and squared norm are constant. On the collision complement $X\log\Delta=i\sum_j|A_j|^2$ locally, hence $XB=0$. Each orbit stays in a compact collision-free set since $B$ is positive and the sphere is compact.
* The field is divergence free: it is the constant complex structure times the gradient of $\log|\Delta|$ on the centered linear space. Sphere measure is preserved as well. Indeed $X$ has no radial component at any radius there, so its divergence is its tangential divergence on each sphere. The excluded diagonals are null.
* Birkhoff applied to the bounded observables
$$
 f_{ab}=\frac1N\sum_j z_j^a\bar z_j^b,\qquad a,b\ge0
$$
gives their time averages simultaneously almost everywhere. The positions remain in a fixed disk, so compactness and polynomial density give weak convergence of the empirical averages there. For $a\ne b$ the integrand acquires the character $e^{i(a-b)\theta}$ upon rotation. By the same density the limit is radial iff all these off-diagonal moments vanish.

## Range identity

For every $f\in L^2(\mu)$, with $P$ the orthogonal projection onto the flow invariants, one has
$$
 \|Pf\|_2^2=\inf_p\|f-BXp\|_2^2 ,
$$
where $p$ runs over complex polynomials in all coordinates and conjugates, with rational real and imaginary parts of the coefficients. In particular $BXp$ has no denominators: $B$ cancels all the pair poles.

Indeed, $BXp=X(Bp)$, with $Bp$ bounded and its derivative bounded on the collision complement. Time integration gives zero average. Conversely let $u\in L^2$ be orthogonal to all $BXp$. This also holds with smooth test functions in place of $p$: extend smoothly to a neighborhood with cutoff and approximate in $C^1$ on a box by polynomials, for example using multivariate Bernstein polynomials (each partial derivative is a Bernstein average of scaled first differences). Rational coefficients suffice by continuity and $BX$ has bounded coefficients. For any smooth $\psi$ supported away from the collisions use the test $\psi/B$, extended by zero, to get $\langle u,X\psi\rangle=0$.

For the complete flow $\Phi_t$, the tests $\psi\circ\Phi_t$ still have compact support away from the diagonals since $B$ is conserved. Thus $\langle u,\psi\circ\Phi_t\rangle$ has zero derivative for each $t$. Such tests are dense in $L^2$, proving $u$ invariant. Taking orthogonal complements proves the identity; the time averages realize $P$ by the ergodic theorem.

Consequently a positive answer is equivalent to the existence, for **every** $N\ge4$, every pair of distinct nonnegative integers $a,b$ and every integer $j\ge1$, of a polynomial certificate with squared residual below $1/j$. Each such check uses only rational arithmetic: in a real orthonormal centered basis, for unscaled radius $\sqrt N$ the balanced monomial moment of multi-index $\alpha$ is
$$
 \frac{N^{|\alpha|}(N-2)!\prod_r\alpha_r!}{(N-2+|\alpha|)!}.
$$
Mismatched powers give zero. In the original coordinates contract holomorphic and antiholomorphic indices by the projection matrix $I-\mathbf1\mathbf1^T/N$, summing over permutations instead of the factorial product. Both formulas follow by normalizing a standard circular complex Gaussian; the radial moment factors out. No particular rate in degree follows, and bounding just one residual away from zero would not refute the conjecture: the infimum would have to be positive.
