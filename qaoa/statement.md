# Can finite spin glasses beat the thermodynamic QAOA energy at infinite-size optimal angles?

### Field

Statistical mechanics and quantum computation — Gaussian spin glasses, quantum approximate optimization algorithm (QAOA)

### Statement

For integers $q\ge2$ and $n\ge1$, let $Z_i,X_i$ be Pauli matrices on site $i$ and set

$$
C_n=\frac{1}{\sqrt{q\,n^{q-1}}}
\sum_{i_1,\ldots,i_q=1}^n J_{i_1\ldots i_q} Z_{i_1}\cdots Z_{i_q},
\qquad B_n=\sum_{i=1}^n X_i.
$$

The couplings for **all ordered tuples, including repeated indices**, are independent standard real Gaussians. Thus diagonal energies of two spin strings $\sigma,\tau\in\{\pm1\}^n$ have covariance $(n/q)(\sigma\cdot\tau/n)^q$.

Fix any integer depth $p\ge1$ independent of $n$. For $\theta=(\gamma,\beta)\in\mathbb R^{2p}$ let $U_j=e^{-i\beta_j B_n}e^{-i\gamma_j C_n}$ and $|\theta\rangle=U_p\cdots U_1|+\rangle^{\otimes n}$, where $X|+\rangle=|+\rangle$. Define

$$
v_n(\theta)=\frac1n\mathbb E_J\langle\theta|C_n|\theta\rangle,\qquad
v_\infty(\theta)=\lim_{N\to\infty}v_N(\theta).
$$

The fixed-angle limit exists [2]. Use the **maximization** convention. Prove or disprove the pure $q$-spin version of the finite-size conjecture of Khan et al. [1, §IV A]:

$$
v_n(\theta_*)\le v_\infty(\theta_*)\qquad
\text{for every }q,p,n\text{ above and every }\theta_*\in\operatorname{argmax}_{\theta\in\mathbb R^{2p}}v_\infty(\theta).
$$

The quantifier covers every attaining schedule, with no uniqueness assumption. The same angles are used for every disorder sample and every size. This does not ask about reoptimizing at finite $n$ or exchanging a supremum with the size limit.

### Best known result

Boulebnane et al. [2, September 2026] give the limiting correlation recursion and finite-size control. Khan et al. [1, December 2026] give an exact depth-one expression, report negative leading corrections at the schedules studied for $2\le q\le8$ and $1\le p\le40$, and give finite-size evidence. They explicitly leave the general sign conjectural. This is separate from convergence of the full inverse-size expansion.

Our linked notes give a partial result for review at $p=1$: the leading correction is strictly negative for every $q\ge2$, and two interval calculations establish the strict inequality for **all** $n\ge1$ when $2\le q\le32$. Neither argument settles the general conjecture. We found no general resolution as of 16 December 2026.

### Why it matters

Infinite-size angles allow benchmarking with no per-instance optimization [1,2]. The conjecture asks whether the infinite-size density is an upper benchmark in expectation, even at sizes where truncating the expansion is unreliable [1, §§III–IV].

### How an answer can be checked

A proof needs a uniform argument in the stated parameters and can use the finite path sum and limiting recursion in [1, Eqs. (14)–(22)]. A counterexample needs a certified positive gap **and** a proof of global thermodynamic optimality. For example, at $p=1,q=n=2,\gamma=1,\beta=\pi/8$ the ratio $v_n/v_\infty=e/2>1$, but these angles are suboptimal. The supplied code checks fixed-angle enclosures at small sizes and the partial theorem. A local numerical optimizer does not certify the premise; a general argument needs expert review.

### Sources

1. A. Khan, S. Boulebnane, J. Larson and R. Shaydulin, [Finite-size corrections to the quantum approximate optimization algorithm on arbitrary order spin glasses](https://arxiv.org/pdf/2612.19258v1), December 2026, abstract, Eqs. (2), (5)–(9), (14)–(22), (56)–(59), §§III–IV A, Fig. 4, Table III and Supplement §S4.
2. S. Boulebnane et al., [Decoupling of the QAOA into independent spin-boson systems and high-depth performance on pure and mixed spin glasses](https://arxiv.org/pdf/2609.40309v1), September 2026, Proposition 1 and Supplement Theorem S2.2.
