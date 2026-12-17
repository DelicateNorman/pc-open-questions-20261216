# What is the sharp escape-rate spectral disk for purely dissipative quantum Markov generators in dimensions 3 to 8?

### Field

Open quantum systems — spectra of quantum Markov generators

### Statement

Determine the optimal dimension-dependent coefficient asked for in [1, §6], for each $n\in\{3,4,5,6,7,8\}$.

On complex $n\times n$ matrices take any finite list of traceless jumps $V_j$ with rates absorbed into them and **no Hamiltonian term**:
$$
 G=\sum_j V_j^\dagger V_j,\qquad
 \mathcal L(X)=\sum_j V_j X V_j^\dagger-\tfrac12(GX+XG).
$$
There is no normality, commutation or unitality assumption. Write
$$
 \nu=\max_{\|\psi\|=1}\left(\psi^\dagger G\psi-\sum_j|\psi^\dagger V_j\psi|^2\right)
$$
for the fastest initial loss of pure-state survival probability. For $\nu>0$, how small can the universal constant $c_n$ be such that
$$
 |\lambda+c_n\nu|\le c_n\nu
 \quad\text{for every eigenvalue of every such }\mathcal L?
$$
Equivalently, find the supremum of $R/\nu$, where $R$ is the smallest radius of a disk centered at minus its radius enclosing the spectrum. By [1, §2], $R=\max_{\lambda\ne0}|\lambda|^2/(-2\Re\lambda)$, with empty maximum zero. A supremum need not be attained.

### Best known result

Chruściński et al. [1, November 2026 preprint, Theorems 3.3–3.4 and Appendix B] establish $c_2=1$, a sharp **dimension-independent** bound of 4, and a qutrit example with ratio $9/8$. Section 6 explicitly asks for the fixed-dimension optimum. He [2, December 2026] studies equality for maximal real decay and for a disk optimized over jump representations, different questions from optimizing $R/\nu$.

In the attached partial results for review, put $H=(n/(n-2))^2$. We obtain the sharp ratio for simultaneously unitarily diagonalizable jumps, using the family in [1, Eq. (29)] for the lower bound:
$$
 L_n=\begin{cases}
 H/(H-1),&3\le n\le6,\\
 4/H,& n\ge7 .
 \end{cases}
$$
We also derive $c_n=4/H$ for all $n\ge9$ by centering an adjoint eigenmatrix and averaging escape over a two-dimensional subspace and its complement. In the six dimensions asked about here our bounds are
$$
 L_n\le c_n\le\frac{1}{Ht(1-t)},\qquad t=\frac{H-1}{H-19/60}.
$$
For example $9/4\le c_8\le207507/91840$. We found no resolution of the remaining gap as of 17 December 2026 UTC.

### Why it matters

The disk jointly constrains decay and oscillation using a survival measurement scale. A bound on decay alone misses fast oscillations of coherences; the counterexample already occurs for three levels [1, Example 3.1 and Remark 3.10].

### How an answer can be checked

Prove a universal upper bound and give matching generators or a limiting family, with the pure-state maximum certified. A single explicit example above $L_n$ would be interesting partial progress. Exact eigenmatrix identities and polynomial nonnegativity certificates on the unit sphere can be checked symbolically. Finite samples do not certify an escape maximum. A limiting argument must evaluate nonzero modes before taking the limit.

### Sources

1. D. Chruściński, S. Denisov, W. Tarnowski and K. Życzkowski, [Spectral Disks for Quantum Markov Generators](https://arxiv.org/pdf/2611.23556v1), November 2026, especially §§2–3, §6 pp. 20–21 and Appendices B–C.
2. Z. He, [Invariant structures at quantum Markov spectral boundaries](https://doi.org/10.5281/zenodo.24913887), 7 December 2026, §1 and Theorems 1–3.
