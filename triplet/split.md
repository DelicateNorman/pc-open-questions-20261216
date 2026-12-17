# Splitting lemma: no ancillary modes are needed

**Claim.** For a pure Gaussian covariance $V$, put $D=\mathrm{diag}(V_{ii})$ in party blocks, $X=D^{-1/2}VD^{-1/2}$ and $Y=X-I$. Then local Gaussian unitaries split the state into independent pure pairs on AB, BC, CA and local pure factors if and only if $Y^2$ is block diagonal.

Necessity follows in a split basis. Each subsystem only has cross-covariance with its partner, and each local covariance preserves the factor blocks. The test is invariant under arbitrary invertible local congruences by [the criterion](replica.md), hence under local symplectic transformations. Means are irrelevant.

For sufficiency first reduce each local covariance by Williamson's theorem, so each $D_i$ is diagonal in mode pairs with equal entries within each pair. Thus $D$ commutes with $J=\bigoplus J_i$. In the Euclidean phase space of party $i$, put
$$
 E_{ij}=\operatorname{ran}Y_{ij}\quad (j\ne i).
$$
The two incident ranges are orthogonal since $Y_{ji}Y_{ik}=(Y^2)_{jk}=0$ for distinct $i,j,k$. Each edge $E_{ij}\oplus E_{ji}$ is preserved by $Y$, which has only the off-diagonal map and its transpose there. It vanishes on the remaining local spaces. Its spectrum is symmetric about zero, hence $\|Y\|<1$ by $I+Y>0$.

To turn these Euclidean factors into modes we must check the symplectic form. Purity gives
$$
 X^{-1}=D J X J^T D=(I-Y^2)^{-1}(I-Y).
$$
Since $Y^2$ is block diagonal and $Y$ has zero diagonal blocks, comparing diagonals gives $D^2=(I-Y^2)^{-1}$. Thus $D$ preserves every edge range within its party by functional calculus. Comparing the off-diagonal blocks gives
$$
 D_i J_i Y_{ij} J_j^T D_j=-D_i^2Y_{ij}.
$$
Taking ranges and using invertibility yields $J_i E_{ij}=E_{ij}$. Their orthogonal complement is also $J_i$-invariant. Each such real subspace therefore admits an orthonormal canonical mode basis (successively select a unit vector and its symplectic partner). In this local basis $V=D^{1/2}X D^{1/2}$ splits, and the Gaussian characteristic function factors. Purity of the product implies purity of each factor.

**Real precision variant.** For real $W$ the covariance is made of $W^{-1}$ and $W$ in separate quadratures. Necessity for $W$ follows by restricting the covariance test to the momentum blocks. Conversely if the test holds for $W$, local invertible position changes first whiten its diagonal blocks. Orthogonal changes then split its incident ranges by the same Euclidean construction, and the wavefunction factors immediately. Every position change $q\mapsto Mq$ lifts to a local canonical transformation by $p\mapsto M^{-T}p$.

The statement concerns a Gaussian change of modes, not arbitrary non-Gaussian local tensor factorizations.
