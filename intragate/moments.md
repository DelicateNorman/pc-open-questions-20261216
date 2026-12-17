# A convergent finite-volume test for the unweighted entropy

In [the protocol](haar.md), let $M=D^{b_L}$ be the rank bound and $G=L(L-1)$ the number of gates (a pair of layers has $L-1$ gates). Then $N^2/M\le R\le N^2\le 1$ almost surely. Fix a positive integer $K$ and put
$$
B_K=\sum_{k=1}^K\frac{\mathbb E(1-R)^k-\mathbb E(1-N^2)^k}{k}.
$$
This is a nonnegative increasing sequence (non-strict), with
$$
0\le S_D(L)-B_K\le
(\log M)\min\left\{\mathbb E(1-R)^K,\,
\frac{\sqrt{M}(D+1)^G}{\sqrt{2eK}}\right\}.
$$
Indeed integrate $1/x$ from $R$ to $N^2$ by the finite geometric identity. The remainder is the integral of $(1-x)^K/x$, at most $(1-R)^K\log M$. Use $(1-R)^K\le e^{-KR}\le 1/\sqrt{2eKR}$.

To bound $\mathbb E[1/N]$, condition on all preceding gates. For the normalized current state let the two-site reduced matrix have eigenvalues $\lambda_j$ and orthonormal eigenvectors $v_j$. The step success probability is $Z=\sum_j\lambda_j\|PUv_j\|^2$. Conditional on the past each squared norm has the beta distribution with parameters $(D,D^2-D)$ by normalized complex Gaussians. They need not be independent. Convexity of the reciprocal gives
$$
\mathbb E[1/Z\mid\text{past}]\le (D^2-1)/(D-1)=D+1 .
$$
Since $N$ is the product of the successive probabilities, iteration gives the result. This also proves integrability of $\log N$ and $\log R$ at every finite size.

Every $B_K$ and $\mathbb E(1-R)^K$ is rational and in principle computable. Expand the powers by the binomial theorem. For a term of degree $j$ in $R$ or $N^2$ use $2j$ copies: impose $j$ disjoint swaps on the left-bank outputs for $R^j$, or no swaps for $N^{2j}$. At each independent unitary take the Hilbert–Schmidt projection onto the permutation span (Schur–Weyl duality). Compute it by selecting a linearly independent subset of the permutation matrices by exact elimination and inverting that subset's Gram matrix. All entries before projection are integers. This procedure remains valid when the whole Gram matrix is singular for $2j>D^2$. Contract with the real diagonal projection and the fixed boundary tensors. It is not necessary to infer noninteger replicas from a fit.

For fixed $L$ the bound tends to zero. For example $K=M(D+1)^{2G}L^4$ suffices to make the error $O(L^{-1})$ even along the size sequence at fixed $D$. This is an inefficient but explicit joint truncation, **not** a uniform fixed-copy approximation. The [finite program](replicas.py) implements checks only at small orders. No bound on the scaling of these very large rational contractions follows from the formula.
