# Can the real Morse index of a planar Ginzburg–Landau vortex exceed n(n−1)?

### Field

Mathematical physics — nonmagnetic Ginzburg–Landau vortices, instability and spectral theory

### Statement

For an integer $n\ge1$ take the standard vortex $u_n(r,\theta)=f_n(r)e^{in\theta}$ on $\mathbb R^2$. Here $f_n$ is the positive increasing solution of

$$
f_n''+r^{-1}f_n'-n^2r^{-2}f_n+(1-f_n^2)f_n=0,\qquad f_n(0)=0,\quad f_n(\infty)=1.
$$

On $H^1(\mathbb R^2;\mathbb C)$ viewed as a **real** vector space, use

$$
Q_n(v)=\int_{\mathbb R^2}
\left(|\nabla v|^2+(f_n^2-1)|v|^2+2[\operatorname{Re}(\overline{u_n}v)]^2\right)\,dx .
$$

Let $I_n$ be the supremum of the real dimensions of subspaces on which $Q_n(v)<0$ for every nonzero $v$. Prove or disprove the conjecture of del Pino, Liu, Musso, Wei and Yang [1, after Theorem 1.2]:

$$
 I_n\le n(n-1)\qquad\text{for every integer }n\ge1 .
$$

Count all angular modes and real multiplicities. There is no magnetic field, no restriction to a symmetry class and no zero mode counted in the index. Strict inequality in an example does not disprove the conjecture.

### Best known result

Degree one is stable. Del Pino et al. [1, August 2026] give indices 2 and 6 at degrees two and three. Rens [2, December 2026, Theorems 1–2] reports 12, 20, 30, 36 and 48 at degrees four through eight, conditional on the stated analytic and verification inputs. Thus these calculations support an upper bound, not universal equality. The indices 3 and 4 in Chen et al. [3, Proposition 5.1] are for a restricted space at parameters 8 and 9. We found no resolution for all degrees as of 16 December 2026.

Our accompanying notes give a proof for review of $I_n<n(n-1)$ for $n\ge64$ using a profile barrier and the Dirichlet disk bound [4], and separately derive

$$
\lim_{n\to\infty} I_n/n^2=1-\sqrt3/2+\log((2+\sqrt3)/2).
$$

Even with the large-degree argument, a full proof must cover all remaining degrees, accounting for the hypotheses of any conditional results used.

### Why it matters

The index counts independent perturbations that lower the energy to second order. Instability alone does not give the number of these directions. Related index changes in restricted spaces enter the construction of nonradial entire solutions [1–3].

### How an answer can be checked

For a counterexample give a degree and $n(n-1)+1$ real test fields with a certified negative definite form matrix. For an upper bound, justify the profile estimates, domains, mode multiplicities, bound at infinity and control of every unexamined channel. Exact or interval certificates can check signs and counts, but the link to the full-plane form needs proof. Our programs test the large-degree bound; they do not settle the finite remainder.

### Sources

1. M. del Pino, Y. Liu, M. Musso, J. Wei and W. Yang, [Nondegeneracy and Morse Index of Ginzburg–Landau Vortices](https://arxiv.org/pdf/2608.04976v1), §§1–2, especially p. 4 after Theorem 1.2.
2. D. Rens, [Computer-assisted Morse indices of nonmagnetic Ginzburg–Landau vortices of degrees four through eight](https://arxiv.org/pdf/2612.04434v1), §1, Theorems 1–2, Appendices A, B and G.
3. H.-G. Chen, Y. Liu, J. Wei and W. Yang, [On Brezis’ open problem 2.4](https://arxiv.org/pdf/2610.34979v1), introduction and Proposition 5.1.
4. N. Filonov, M. Levitin, I. Polterovich and D. A. Sher, [Pólya’s conjecture for Euclidean balls](https://arxiv.org/pdf/2203.07696v4), Theorem 1.2.
