# The open-chain computation and its stability

This proof concerns the finite bit operators of [the pressure theorem](pressure.md) after flipping alternate bits. The chain is an intermediate transfer calculation, not an assumption on the classical infinite-volume system. Use even $R$, set
$$
 T_R=\widetilde K_R(0,1),\qquad E_R=\lambda_{\max}(T_R).
$$

## Exact maximum and parity law

On basis words define $a_j$ to delete a one at site $j$ (annihilate the vector if the bit is zero), with sign $(-1)^{\#\text{ ones before }j}$. Its adjoint inserts a one. Inserting or deleting at an earlier site changes the sign at a later one, so the anticommutators are $\{a_i,a_j^*\}=\delta_{ij} I$ and $\{a_i,a_j\}=0$. The signs cancel in nearest-neighbor moves:
$$
 T_R=\sum_{j=1}^{R-1}(a_j^*a_{j+1}+a_{j+1}^*a_j).
$$
This is the open-chain free-fermion calculation; there is no periodic bond to change sign. The orthonormal sine vectors
$$
 b_m(j)=\sqrt{2/(R+1)}\sin(\pi m j/(R+1)),\quad 1\le j,m\le R
$$
diagonalize the path adjacency matrix. Writing $a(b)=\sum b(j)a_j$ for real vectors,
$$
 T_R=\sum_m \lambda_m a(b_m)^*a(b_m),\qquad
 \lambda_m=2\cos(\pi m/(R+1)).
$$
The transformed modes have the same anticommutators; the mode number operators are commuting projections. Applying the creation operators of any subset to the vacuum in fixed order gives a normalized joint eigenvector by these relations, and distinct subsets are orthogonal. Hence
$$
 E_R=\sum_{m\le R/2}\lambda_m,\qquad E_R/(2R)\longrightarrow 1/\pi.
$$
The top vector fills the positive modes. Let $P$ project onto their one-particle span. Denote the probability of a measured bit word in this vector by its squared amplitude. The probability of ones on a specified set $S$ is $\det P_{S,S}$: annihilating those bits in order has squared norm equal to that probability; expanding the annihilators in modes gives the sum of squared minors of the filled sine vectors with rows in $S$, which is the determinant by Cauchy–Binet. Inclusion-exclusion gives every word.

In the bulk the limiting kernel is
$$
 S(i,j)=\begin{cases}1/2&i=j,\\
 \sin(\pi(i-j)/2)/(\pi(i-j))&i\ne j.\end{cases}
$$
Indeed $P_{ij}$ is the difference of two cosine sums at $i-j$ and $i+j$, each divided by $R+1$. At fixed difference the first converges by Riemann summation. The second is bounded by $C/\min(i+j,2(R+1)-i-j)$ by the geometric sum. Thus fixed windows far from the ends converge to a consistent law with the stated inclusion probabilities; the same is true in spatial average. Write $\nu$ for this law. It is translation invariant and mixing: in the determinants for two separated finite patterns the cross entries tend to zero, and cylinder events suffice by approximation. It is also invariant under bit complement: inclusion-exclusion gives kernel $I-S$ for the complement, equal to $S$ conjugated by alternating signs.

## Near-maximum vectors

For any sequence of unit vectors $\psi_R$ with
$E_R-\langle T_R\rangle_{\psi_R}=o(R)$,
the spatial average of each fixed word function $g$ in their diagonal bit distributions tends to $\nu(g)$. We supply details because the spectral gap of this chain is not uniform.

Let $D_R$ be the expected total number of missing positive modes and occupied negative modes. The energy deficit weights each such error by $|\lambda_m|$. The modes with $|\lambda_m|\le\delta$ are $O(\delta R+1)$ in number for $0<\delta<1$, and the other errors total at most the deficit divided by $\delta$. Thus $D_R=o(R)$. With $e_j$ the coordinate vectors, define
$$
 b_j^-=a((I-P)e_j),\qquad b_j^+=a(P e_j)^* .
$$
Both kill the top vector. Orthonormality gives
$\sum_j(\|b_j^-\psi_R\|^2+\|b_j^+\psi_R\|^2)=D_R$.
Each of these operators and its adjoint has norm at most one, by the anticommutation relations.

Expand a word indicator as a product of bit projections $a_j^*a_j$ and their complements. Substitute $a_j=b_j^-+(b_j^+)^*$ and move all unstarred $b$ operators to the right using anticommutation. All contractions are scalars of magnitude at most one; only a bounded number of terms depending on the window length occurs. Scalar terms give precisely the top-vector expectation. Every other term has either a rightmost annihilator or a leftmost adjoint, so its expectation in $\psi_R$ is bounded by $\|b_j^\pm\psi_R\|$ at one of the original sites. Averaging the absolute deviations over windows gives $O_k(\sqrt{D_R/R})$ by Cauchy–Schwarz. This proves the assertion by linearity.

In particular if $\nu(g)=0$ and $V_R$ is as in [the upper bound](upper.md), then
$$
 \lim_{\eta\to0}\limsup_{R\to\infty}
 \frac{\max\{E_R,\lambda_{\max}(T_R+2\eta V_R)\}-E_R}{2R|\eta|}=0 .
$$
Otherwise take a contradicting diagonal sequence $\eta\to0$, $R\to\infty$ and maximizing vectors of the perturbed operators. Their deficits are at most $4|\eta|R$ since $\|V_R\|\le R$. Their expectation of $V_R/R$ must therefore tend to zero, which contradicts a positive normalized gain.
