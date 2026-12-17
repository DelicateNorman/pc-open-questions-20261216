# Does the output from a pure product state majorize all others under repeated depolarizing channels?

### Field

Quantum information — noisy quantum channels and spectral inequalities

### Statement

For a local Hilbert space $\mathbb C^d$, $d\ge2$, fix the depolarizing channel
$$
 D_{p,d}(X)=(1-p)X+\frac p d\operatorname{Tr}(X)I_d,\qquad
 0\le p\le\frac{d^2}{d^2-1}.
$$
Write $K_k(A)$ for the sum of the $k$ largest eigenvalues of a Hermitian matrix, counting multiplicities. For integer $n\ge1$ put $P_0=(|0\rangle\langle0|)^{\otimes n}$, where $|0\rangle$ is the first computational basis vector. Resolve the conjecture of Song, Wang, Tomamichel and Fang [1, Eq. (2)]:

**For every density matrix $\rho$ on $(\mathbb C^d)^{\otimes n}$, is**
$$
 K_k(D_{p,d}^{\otimes n}(\rho))\le K_k(D_{p,d}^{\otimes n}(P_0))
 \qquad (1\le k\le d^n)?
$$

The dimensions and ranks are integers. Equality at $k=d^n$ follows by trace preservation. The input may be entangled across uses, with the same channel on each site. On the right take all products of $n$ entries of the list consisting of $1-p+p/d$ once and $p/d$ repeated $d-1$ times, and sort in decreasing order. Include $p>1$, where the single-site ordering reverses. Give a general proof or one certified violation.

### Best known result

The 13 November 2026 version of [1] leaves the exact comparison open in §5. For fixed $d,p$ away from the trivial cases, Theorems 1 and 4 give an additive $O_{d,p}(n^{-1/2})$ spectral deficit bound and an exact shifted log-determinant comparison. Those allow a positive deficit at a specific rank. A counterexample in [2] uses independently chosen subset states, whereas here all marginals must come from the same input.

The public note [3] reports the two-use result throughout the physical interval, a neighborhood of complete depolarization for every fixed $d,n$, and a four-qubit interval including $19/29\le p\le4/3$. See also [2, 4, 5] on compatible marginals and [6] on uniform weights. At four qubits the two-body marginal sum is understood [4, 5]; controlling the three-body sum in isolation would suffice but is stronger than needed.

We submit for review the full comparison at $d=2,n=4$ for $14/41\le p\le4/3$. At rank two we get $2/11\le p\le4/3$. We compare the three-body deficit with the two-body deficit using three copies and an exact positive-matrix certificate. We do not require a nonnegative three-body deficit. This does not settle the unrestricted conjecture.

### Why it matters

A positive answer would order the outputs for all convex unitarily invariant spectral functionals simultaneously. It would bound the advantage of entangled codewords in tests against the maximally mixed state at each finite blocklength [1, §1].

### How an answer can be checked

For a counterexample give $d,n,p$, a normalized input or a vector to normalize, and a rank-$k$ subspace whose output probability exceeds the reference prefix. Rational complex data suffice in principle: convexity reduces a strict violation to a pure input, and strictness persists under sufficiently small perturbations, including in the span of independent test vectors. We supply an exact checker for small witnesses. A positive proof must cover all dimensions, blocklengths, inputs and ranks; our separate checker verifies only the finite inequalities used in the four-qubit result.

### Sources

1. Z. Song, X. Wang, M. Tomamichel and K. Fang, [Approximate majorization and high-order capacity of quantum depolarizing channels](https://arxiv.org/pdf/2609.37240v2), 13 November 2026, Eqs. (1)–(2), Theorems 1 and 4, §5.
2. Z. Song and L. Chen, [A counterexample to the strong spin alignment conjecture](https://arxiv.org/pdf/2603.25410v1), §§II–III, especially Conjecture 2 and Proposition 3.
3. Y. Yu, [Exact output majorization for depolarizing channels in finite parameter ranges](https://doi.org/10.5281/zenodo.24658451), 29 November 2026, PUBLIC_NOTE.md §§1–4 and open problems.
4. J. Vats, [The Weight-Two Erasure Sector of the Four-Qubit Depolarizing Majorization Conjecture](https://doi.org/10.5281/zenodo.24866749), 5 December 2026, main manuscript on the four-qubit sectors.
5. [Compatible-marginal spin alignment on three qubits and the uniform pair layer on four qubits](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130), 26 November 2026, lower-tail estimate.
6. Y. Zhang, [Song–Chen Conjecture 2 at n = 4: a proof for uniform weights](https://yuxuanzhang1995.github.io/assets/pdf/agentic/songchen-n4.pdf), 20 June 2026, §§2–3, 6.
