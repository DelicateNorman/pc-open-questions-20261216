# Does zero third genuine multi-entropy characterize Gaussian triangle states?

### Origin

Newly posed from my own research

### Field

Quantum information — multipartite entanglement and continuous-variable Gaussian states

### Statement

Let $A,B,C$ each contain a positive finite number of bosonic modes. Consider an arbitrary normalizable pure Gaussian state $|\psi\rangle$. Up to displacements, its position wavefunction is proportional to $\exp[-q^T(R+iL)q/2]$ with $R,L$ real symmetric and $R>0$. Do not assume permutation symmetry or $L=0$.

On nine copies indexed by $(j,k)\in(\mathbb Z/3)^2$, let $U$ cyclically send the $A$ factors to $(j+1,k)$, the $B$ factors to $(j,k+1)$, and keep $C$ fixed. Define
$$
 Z=\langle\psi^{\otimes 9}|U|\psi^{\otimes 9}\rangle,\qquad
 p_X=\operatorname{Tr}(\rho_X^3),\quad \rho_X=\operatorname{Tr}_{\bar X}|\psi\rangle\langle\psi|
$$
for $X=A,B,C$. The order-three genuine Rényi multi-entropy [1,2] is
$$
 G=\frac1{12}\log\frac{(p_Ap_Bp_C)^3}{Z^2}.
$$
The overlap $Z$ is positive for these states [2].

Call the state a **Gaussian triangle** if, after a Gaussian unitary on each party separately (a local affine symplectic change of canonical variables), its modes split into a tensor product of pure Gaussian factors, each shared by at most two parties. A pair factor may involve many modes; local factors and absent edges are allowed. Use the given modes, with no ancillas or limits.

**Prove or disprove that $G=0$ implies a Gaussian triangle.** The converse holds by factorization. Equivalently, is $G$ strictly negative on every non-triangle in this class? The equivalence follows from the small-coupling result and continuous interpolation in the attached notes. The question concerns Gaussian mode decompositions, not arbitrary abstract Hilbert space factorizations.

### Best known result

Camargo and Nishida [1, (2.10)–(2.12), §§3–4, 6] discuss triangle nullity, compute fully symmetric examples, and prove that order two vanishes for every pure bosonic Gaussian state. They raise a related sign question. Camargo, Iizuka and Nishida [2, (19)–(20)] give a Fourier formula for arbitrary complex kernels and a nonzero order-three example. Berthière and Gaudin [3] obtain the nonpositive sign above order two in their Lifshitz setting. The sign of a junction logarithm in a free scalar field [5] is a different statement.

We propose the converse at order three for arbitrary finite mode counts. We found no proof or counterexample as of 17 December 2026 UTC. Our attached results for review prove it for one mode per party using [4], and for arbitrary sizes if one pair of parties has zero cross-covariance. They also give a local test for Gaussian triangle structure.

### What has been tried

The entire assertion reduces to a real positive definite matrix $W$ in three blocks, interpreted as a real wavefunction precision. Write $D$ for its block diagonal, $m$ for its size, and $C_i$ for $2W$ with the off-diagonal blocks incident to party $i$ halved. Then
$$
 e^{12G}=Q(W)=\frac{2^m\det(3D-W)^2\det W}{\prod_{i=1}^3\det C_i}.
$$
The split occurs exactly when $(W-D)D^{-1}(W-D)$ is block diagonal. Even for a complex wavefunction the same ratio, applied to twice its phase-space covariance, gives $e^{24G}$ and the same block test applies.

An equivalent inequality for triples of positive matrices factors into squares for commuting triples. Noncommuting triples can attain equality. Along any fixed non-triangle ray from the identity the first nonzero term has the strict sign at fourth order, but this does not rule out a later zero. We checked the reduction against direct nine-copy contractions.

### Why it matters

Order two cannot distinguish even an entangled three-party Gaussian state from a product by this signal [1]. A positive answer would give an exact test at the next integer order for whether all the correlations can be supplied by independent Gaussian sources on pairs and local processing by Gaussian unitaries.

### How an answer can be checked

A counterexample can give positive block sizes and a real positive definite $W$ for which $Q=1$ but the split test fails. A rigorously certified $Q>1$ also disproves the assertion via the interpolation argument. The checker accepts rational matrices, checks strict positivity by leading minors and uses exact arithmetic throughout. Algebraic data with certificates or an analytic construction are equally acceptable. A proof must cover all finite sizes, including singular cross-blocks and arbitrarily strong finite squeezing.

### Sources

1. H. A. Camargo and M. Nishida, [Genuine Multi-Entropy of Fully Symmetric Gaussian States](https://arxiv.org/pdf/2609.30754v2), October 2026 version.
2. H. A. Camargo, N. Iizuka and M. Nishida, [Collapse of Genuine Multi-Entropy in Gaussian States](https://arxiv.org/pdf/2612.15680v1), December 2026.
3. C. Berthière and P. Gaudin, [Genuine multientropy, dihedral invariants and Lifshitz theory](https://arxiv.org/pdf/2509.00593v4), November 2026 version, (23) and related examples, [journal](https://doi.org/10.1103/vcqd-rkmn).
4. J. Eisert, T. Tyc, T. Rudolph and B. C. Sanders, [Gaussian quantum marginal problem](https://arxiv.org/pdf/quant-ph/0703225v2), Corollary 2, July 2007 version.
5. C.-T. Ma, [Negative Junction Logarithms in Scalar Multipartite Entanglement](https://arxiv.org/pdf/2611.04220v1), November 2026, (4)–(9).
