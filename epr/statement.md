# Does the augmented EPR Hamiltonian admit a classical randomized polynomial-time ground-energy algorithm?

### Field

Quantum many-body physics — computational complexity of spin Hamiltonians

### Statement

Marwaha and Sud [1, Conjecture 2] ask whether the augmented EPR problem (EPR star) is in BPP. Consider the following fixed-interaction formulation with rational data.

Fix any rational $-1<b<1$ with $b\ne0$. On each edge of an arbitrary undirected graph on $n$ qubits use the **same** two-qubit interaction
$$
K_b=(1+b)|\psi^+\rangle\langle\psi^+|+(b-1)|\phi^-\rangle\langle\phi^-|
=\tfrac12(bI+X\otimes X+bY\otimes Y-Z\otimes Z),
$$
where $X,Y,Z$ are Pauli matrices, $|\psi^+\rangle=(|01\rangle+|10\rangle)/\sqrt2$ and $|\phi^-\rangle=(|00\rangle-|11\rangle)/\sqrt2$. Let
$$
H_b=\sum_{ij\in E} w_{ij}(K_b)_{ij}.
$$
The input gives the loopless graph, positive rational weights of at most polynomial magnitude, and rational thresholds $L<U$ with $U-L\ge1/\operatorname{poly}(n)$. Use binary encoding. Promised either $\lambda_{\min}(H_b)\le L$ or $\lambda_{\min}(H_b)\ge U$, decide which.

Is this promise problem in BPP for every such fixed $b$? That is, does each fixed interaction admit a classical randomized algorithm running in polynomial time on every run and correct with probability at least $2/3$ on every promised instance? A uniform algorithm also suffices. There are no fields, restrictions on graph degree, or bipartiteness assumptions.

### Best known result

The three omitted parameters in $[-1,1]$ are tractable. At $b=1$ the energy minimum is zero. At $b=0$ a common rotation gives a ferromagnetic XY interaction covered by Bravyi and Gosset [2]. At $b=-1$ a basis change and scaling give ordinary EPR. Chen and Liu [3, November 2026 revision, Appendix C.7] resolve [1, Conjecture 1] on arbitrary graphs. For general $b$, a polynomial-time **quantum** algorithm follows from the Suzuki–Fisher condition and [4, Corollary 1].

Our accompanying argument applies [3, Corollary C.16] on bipartite graphs for every $b$ in the interval. We also show a quantitative obstruction on odd cycles to extending that particular six-vertex construction by changing the individual wire bases. This is a restriction on a method, not a hardness result. The authors' reference [5] lists EPR star separately. We found no solution for all fixed interior parameters on unrestricted graphs as of 16 December 2026.

### Why it matters

This family lies at the boundary of the complexity classification for positive sums of a single symmetric two-qubit interaction [1]. It tests how far the efficient classical simulation of ordinary EPR persists when the other triplet projector is split off in energy.

### How an answer can be checked

A positive answer needs a proof of absolute accuracy at the promise scale, of the success probability and of polynomial bit complexity, including for frustrated graphs. A fixed relative error in an extensive energy does not suffice. The attached examples test the Bell basis, energy shift, imaginary-time trace and odd-cycle obstruction. A negative answer needs a complexity-theoretic argument for a fixed parameter; failure of one simulation scheme is insufficient.

### Sources

1. K. Marwaha and J. Sud, [A complexity phase transition at the EPR Hamiltonian](https://arxiv.org/pdf/2604.13026v1), April 2026, Definition 1, Eq. (2), Conjecture 2 and §6.
2. S. Bravyi and D. Gosset, [Polynomial-Time Classical Simulation of Quantum Ferromagnets](https://doi.org/10.1103/PhysRevLett.119.100503), PRL **119**, 100503 (2017), [Eqs. (1)–(2), Theorem 1](https://arxiv.org/pdf/1612.05602).
3. X. Chen and K. Liu, [An FPRAS for Counting Common Bases of Two Matroids](https://arxiv.org/pdf/2610.06724v2), Remark A.4 and Appendices C.6–C.7.
4. S. Bravyi, D. Gosset, Y. Liu and B. Wong, [Efficient quantum algorithm for Heisenberg spin systems](https://arxiv.org/pdf/2607.14401v1), July 2026, Definition 1 and Corollary 1.
5. [Quantum Max-Cut reference, Open Questions: Classical algorithms for EPR star](https://github.com/marwahaha/quantum-maxcut-reference/blob/5ede448dbedbed41f3f50188c4947f7d646d2612/open_questions.md#classical-algorithms-for-epr-star), October 2026.
