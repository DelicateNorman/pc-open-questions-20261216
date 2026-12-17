# What is the exact contextuality degree of the five-qubit elliptic Pauli quadric?

### Field

Quantum foundations — state-independent contextuality and compatible Pauli measurements

### Statement

Determine the minimum number $d_*$ of violated context constraints for the five-qubit elliptic quadric $Q^-(9,2)$ [1, §13, item 2].

Take labels $v=(x,z)$ with $x,z\in\mathbb F_2^5$, indexed by $j=0,\ldots,4$. Keep all nonzero labels with
$$
 Q(v)=x\cdot z+x_0+z_0=0
$$
over $\mathbb F_2$. This gives 495 observables. Use the Hermitian tensor product $P_v$ whose factor on qubit $j$ is $I,X,Z,Y$ for $(x_j,z_j)=(0,0),(1,0),(0,1),(1,1)$ respectively, with the usual Pauli matrices ($Y=iXZ$).

Use each **unordered** triple $\{u,v,u+v\}$ once, for distinct retained labels $u,v$ with $B(u,v)=x_u\cdot z_v+z_u\cdot x_v=0$ in $\mathbb F_2$. The third label is retained, the three operators commute, and there is a sign $\sigma_C\in\{\pm1\}$ such that their product is $\sigma_C I_{32}$. There are 19,635 such contexts $C$.

Assign a fixed value $\epsilon_v\in\{\pm1\}$ to each retained label, independent of its context. What is the exact integer
$$
 d_*=\min_{\epsilon}\#\{C:\prod_{v\in C}\epsilon_v\ne\sigma_C\}?
$$
All assignments are allowed. In particular no symmetry of the minimizing assignment is assumed.

### Best known result

Li, Gupta and Ganesh [1, version of 11 December 2026] list $5775\le d_*\le7087$. The upper bound is from Muller et al. [2]. The paired-eigenvalue (Kramers) bound of Jonah [3], also treated by Donahue [4], gives the stronger lower bound 6501. We found no exact resolution as of 17 December 2026 UTC.

Our attached partial result for review is
$$
 6528\le d_*\le7087 .
$$
For the lower bound we combine the Pauli square and trace identities of [3] with arithmetic restrictions on the characteristic polynomial and a low-rank test. Two separate programs exclude violation counts 6501 through 6527. One candidate polynomial passes these necessary tests at 6528; this does not supply an assignment. For the upper bound we independently found a 495-bit assignment and checked it using both the binary Pauli rule and direct operator products.

### Why it matters

In the sum of the 19,635 triple correlators weighted by $\sigma_C$, ideal quantum mechanics predicts 19,635 in every state. The exact upper bound for context-independent value assignments and their mixtures is $19635-2d_*$ [1, §10]. Thus each additional forced violation lowers the classical limit by two.

### How an answer can be checked

Give an assignment attaining the proposed count and a matching universal lower bound. The assignment can be checked by enumerating all lines. For a computer-assisted exclusion of smaller counts, provide a reproducible exhaustive argument or a verifiable unsatisfiability certificate, including any symmetry reductions. A search that fails to improve the assignment does not prove optimality.

### Sources

1. Z. Li, A. Gupta and V. Ganesh, [Contextuality Degrees of the Four-Qubit Pauli Space and Its Quadrics](https://arxiv.org/pdf/2610.26465v2), §§4, 10, 13 and Table 2, December 2026 revision.
2. A. Muller, M. Saniga, A. Giorgetti, F. Holweck and C. Kelleher, [A new heuristic approach for contextuality degree estimates and its four- to six-qubit portrayals](https://doi.org/10.1088/1751-8121/add22b), 2025; [preprint](https://arxiv.org/pdf/2407.02928v1), p. 24 and Table 3.
3. B. W. Jonah, [Structure theorems for hyperplane completions in Pauli contextuality](https://doi.org/10.5281/zenodo.23538829), 21 October 2026, Theorem 1 and §6.
4. A. S. Donahue, [Spectral bounds and their limits in Pauli contextuality](https://github.com/0thernes/pauli-contextuality-lab/blob/5c4a55e41181b88e347a823091602fa394859690/papers/spectral-bounds/unified-contextuality.md), Theorem 2 and §9.4; [five-qubit bound](https://github.com/0thernes/pauli-contextuality-lab/blob/5c4a55e41181b88e347a823091602fa394859690/lean/HoggarBound/Kramers.lean), December 2026 snapshot.
