# Subsequential environments select fixed points

Continue with [exchange and deletion](switch.md). For any sequence $n\to\infty$ pass to a subsequence such that for each fixed choice of numbers $k_v$ of marked distinct copies at each vertex,
$$
 R_{n,S}\longrightarrow \int \bigotimes_v R_v^{\otimes k_v}\,d\mu(R),\qquad
 R_v\succeq0,\quad\operatorname{Tr}(G_vR_v)=1.                          \tag{3}
$$

Here is a direct finite-dimensional de Finetti argument. On an $h$-dimensional register take a POVM of $h^2$ linearly independent Hermitian effects. For example the rank-one projectors onto basis vectors and onto $|j\rangle+|k\rangle$, $|j\rangle+i|k\rangle$ for $j<k$ span, and one can conjugate by the inverse square root of their sum. Measure every register of $\rho_n$ with its chosen POVM and extract a subsequential limiting distribution for the tuple of empirical frequency vectors. Conditional on all counts, the samples are uniform and independent between vertex species, by separate permutation invariance. For fixed sample sizes, sampling without replacement differs from independent sampling by $O(1/n)$ by the collision bound. Linear inversion of the measurement map gives the formula for marginals of $\rho_n$ with trace-one Hermitian matrices in place of $R_v$.

The inverted matrices are positive almost surely. Indeed test one register with any rank-one projector and further distinct registers with effects from the POVMs. Nonnegative probabilities imply that the integral of the rank-one expectation times each monomial of the frequencies is nonnegative. Nonnegative continuous functions on the product of simplices are uniformly approximated by nonnegative combinations of such monomials (take their expectations at independent empirical frequencies of increasing sample size). Testing with the negative part of the rank-one expectation gives the claim, using a countable dense set of unit vectors. Conjugation by $G_v^{-1/2}$ yields (3).

## Factorization

In (1), leave copies $a,b$ marked and then contract $b$ with $G_u$ as above. By (3), almost surely
$$
 R_v=\operatorname{Tr}_{u}\big[(I\otimes G_u)B_e(R_v\otimes R_u)B_e\big]      \tag{4}
$$
with $B_e$ extended by identity on the other legs. To justify individual rather than averaged equalities, use the extra marked copies at each vertex. Testing each with arbitrary matrices multiplies the integrand of the identity by arbitrary products of linear functionals in the $R_w$. In particular one can integrate each component of the difference against its own conjugate. There are finitely many such components and orientations.

Fix $R_u$. The map on the right acts on the $e$ leg of $R_v$ only. On a positive matrix $X$ on this leg it gives
$$
 T(X)=\operatorname{Tr}_u[(I\otimes G_u)(B_e\otimes H_X)],\qquad
 H_X=\langle\Omega_e|(X\otimes R_u)|\Omega_e\rangle
$$
where $H_X$ is on the remaining legs of $u$. As $H_X\succeq0$ and $\operatorname{Tr}_{u,e}B_e=I$ (trace out just the $u$ end), the output lies between $\lambda_{\min}(G_u)\operatorname{Tr}(H_X)I$ and $\lambda_{\max}(G_u)\operatorname{Tr}(H_X)I$. Thus a nonzero PSD fixed vector is positive definite, and any two are proportional: subtract the largest multiple of one leaving the other PSD, obtaining a singular PSD fixed vector, necessarily zero.

Testing $R_v$ on the other legs with arbitrary positive matrices gives PSD fixed vectors by (4), including a nonzero one when testing with the identity. Since positive matrices span, $R_v$ is a product across that single-leg cut. Applying this to every leg gives
$$
 R_v=\bigotimes_{e\ni v} m_{v,e}/Z_v,\qquad
 \operatorname{Tr}m_{v,e}=1,\qquad Z_v=\operatorname{Tr}(G_v\bigotimes_{e\ni v}m_{v,e}).
$$
Here the division is once per vertex; $m_{v,e}$ is the incoming message. Inserting these products into (4) gives, with $C_{u,e}$ as in the [statement](statement.md),
$$
 m_{v,e}=\frac{\operatorname{Tr}(m_{v,e}^{\mathsf T}m_{u,e})}{Z_u}\,C_{u,e}^{\mathsf T}.
$$
Indeed the inner Bell contraction gives the scalar overlap, and the outer one contracts $C_{u,e}$ against a Bell operator, giving its transpose. The overlap is positive since both messages are definite. This is exactly norm BP.

For comparison with [1, Definitions 4 and 15] in the statement, the paired message function there has matrix proportional to $m_{v,e}^{\mathsf T}$. The trace pairing sums $G_{ij}m_{ji}$, while their entrywise product sums $G_{ij}\mu_{ij}$. Consequently the paired update sends $C_{u,e}$, with no further transpose, as required. A definite matrix has positive total entry sum, so changing from trace normalization to their normalization is possible in both directions. The scalar factors cancel in the quotient.

Writing $Z_e=\operatorname{Tr}(B_e(m_{v,e}\otimes m_{u,e}))$, (2) now gives
$$
 \lim\frac{Z_{n-1}}{Z_n}=\int \frac{\prod_e Z_e}{\prod_v Z_v}\,d\mu.
$$
Thus every cluster value of consecutive growth ratios $Z_n/Z_{n-1}$ lies between the smallest and largest fixed point Bethe values. The fixed point set is nonempty by Brouwer and compact, with all outputs bounded away from singularity by positive definiteness. Taking geometric means gives the same bounds for the $n$th roots. In particular one fixed point, or even just one common Bethe value across all fixed points, suffices for convergence to the proposed value.
