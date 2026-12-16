# Does Yang pairing maximize the largest eigenvalue of every even fermionic reduction?

### Field

Quantum many-body theory — fermionic reduced density matrices, pairing and off-diagonal long-range order

### Statement

Resolve the finite, even case of C. N. Yang's pairing conjecture [1, Conjecture 5.6; 2, §II.5]. Take $2n$ identical fermions in $2m$ orthonormal orbitals and retain $2k$ particles, with $1\le k<n<m$. Put $H=\mathbb C^{2m}$ and give each exterior power the orthonormal ordered determinant basis. For a unit vector $\Psi\in\wedge^{2n}H$ define

$$
 A_{I,J}=\langle e_I\wedge e_J,\Psi\rangle,\qquad \gamma^{(2k)}_\Psi=A A^*,
 \quad |I|=2k,\quad |J|=2(n-k).
$$

Here the inner product is linear in the second entry. The product vanishes on repeated orbitals and otherwise has the permutation sign. This reduction has trace $\binom{2n}{2k}$, **not** one.

Prove or disprove that every such state satisfies

$$
 \lambda_{\max}(\gamma^{(2k)}_\Psi)\le
 \frac{\binom nk\binom{m-n+k}{k}}{\binom mk}.
$$

The proposed optimizer is the normalized $n$-th exterior power of $\omega=\sum_{i=1}^m e_{2i-1}\wedge e_{2i}$. Impose no pairing restriction on competing states. Uniqueness is not required.

Equivalently, bound $\|X\wedge Y\|^2$ by the same expression for arbitrary unit complex forms of degrees $2k$ and $2(n-k)$. Indeed maximizing $|\langle\Psi,X\wedge Y\rangle|^2$ over $X,Y$ gives the top eigenvalue, whereas maximizing first over $\Psi$ gives the squared wedge norm. The normalized powers of the same $\omega$ attain the displayed value by counting the ways to split the occupied pairs.

### Best known result

The two-particle case is Yang's theorem [1, Theorem 5.5]. Exchanging the factors or using the complementary form in the top exterior product also handles any case where one of $k,n-k,m-n$ equals one. See [3] for the reduced-state formulation and trial value and [4] for restricted exterior-product bounds. Reuvers [2, Theorem 8 and Appendix D.6, 14 December 2026] proves the optimal leading term for fixed $k$ away from full filling, with upper bound $[n(1-n/m)]^k/k!+O_k(n^{k-1/2})$, and explicitly distinguishes the open exact problem. We found no general proof or counterexample as of 16 December 2026.

Our notes give a local maximality argument modulo unitary symmetry for arbitrary complex perturbations. In the balanced case $m=3k,\ n=2k$ we also show that a higher global maximum would admit a diagonal trilinear optimizer with overlap amplitude below $1/3$ with every paired input. These partial results are offered for review; they do not exclude a better distant state.

### Why it matters

The eigenvalue measures how much occupation can concentrate in one collective $2k$-fermion mode. The question asks whether ordinary pair condensation already attains the largest possible concentration even when larger clusters are allowed [1–2].

### How an answer can be checked

A counterexample can give two sparse lists of determinant coefficients. By continuity, a strict violation always admits Gaussian integer coefficients after clearing denominators; the linked checker compares exact squared norms without normalizing by square roots. A proof must handle all finite dimensions and all complex forms, including directions outside a fixed pairing basis. Numerical searches, leading asymptotics and local optimality cannot settle that step.

### Sources

1. R. Reuvers, [An algorithm to explore entanglement in small systems](https://arxiv.org/pdf/1711.07943v3), §5, Theorem 5.5, Conjecture 5.6 and Table 1 (2018).
2. R. Reuvers, [A quantitative de Finetti theorem for fermion pairs](https://arxiv.org/pdf/2612.22877v1), §II.5, Theorem 8, Appendix D.6 and historical references [99–100] (2026).
3. E. A. Carlen, E. H. Lieb and R. Reuvers, [Entropy and entanglement bounds for reduced density matrices of fermionic states](https://arxiv.org/pdf/1403.3816v3), Theorem 2.7 and Corollary 3.7, trace-one convention (2016).
4. Z. Luo, [On Maximum Norm of Exterior Product and A Conjecture of C. N. Yang](https://arxiv.org/pdf/1409.3931v4), §2 and Theorems 1–2, real forms (2015).
