# What is the exact universal convergence radius of the Fer product for a driven qubit?

### Field

Quantum dynamics — time-dependent Hamiltonians and unitary product expansions

### Statement

Determine the exact universal radius asked about by Bagnasacco and Giovannetti [1, §VI], in the following sense. Set $\hbar=1$. On any finite interval $[0,T]$ take a traceless Hermitian $2\times2$ Hamiltonian $H_1(t)=h(t)\cdot\sigma$ with real integrable coefficients in the Pauli basis. Let $U'=-iH_1 U$, $U(0)=I$. Recursively put
$$
 F_j(t)=-i\int_0^t H_j(s)\,ds,\qquad
 H_{j+1}=e^{-F_j}H_j e^{F_j}
 -\int_0^1 e^{-\lambda F_j}H_j e^{\lambda F_j}\,d\lambda ,
$$
with all quantities in the second formula evaluated at the same time. Write $K_j=\int_0^T\|H_j(t)\|_{\rm op}\,dt$.

Find the supremum $R_{\rm Fer}\in(0,\infty]$ of the $R$ such that **for every such drive with $K_1<R$**,
$$
 \lim_{N\to\infty}\left\|U(T)-e^{F_1(T)}e^{F_2(T)}\cdots e^{F_N(T)}\right\|_{\rm op}=0 .
$$
The product is in the order displayed. Equivalently one can allow general qubit Hamiltonians and use the integral of half the spectral width: the scalar part changes only the overall phase in the first exponential. The question concerns convergence to the propagator. It does not require finite termination or prescribe a convergence rate.

### Best known result

Bagnasacco and Giovannetti [1, November 2026, §§IV–VI] derive a sharp single-step bound on $K_{j+1}$ in terms of $K_j$ alone, giving $R_{\rm Fer}\ge\rho$ with $\rho\approx6.2106$. In [1, Eq. (62)], let $\eta(0)=0$, $\eta(x)=|e^{-ix}-\sin(x)/x|$ for $x>0$ and $x_*$ be its first positive maximum point. Then
$$
 \rho=\min_{0<x\le x_*,\ \eta(x)>1}
 \frac{\int_0^x\sqrt{\eta(x)^2-\eta(s)^2}\,ds}{\eta(x)-1}.
$$
The earlier general Hermitian bound is about 2.6058 [2]. The termination results in [3] concern a different question. We found no determination of the exact radius as of 17 December 2026 UTC.

Our attached partial result for review is
$$
 K_1\le \rho+4\cdot10^{-8}\ \Longrightarrow\ K_3<\rho,\qquad
 R_{\rm Fer}\ge\rho+4\cdot10^{-8}.
$$
The proof uses a signed component of the next velocity that is lost in the single-step length estimate. A separate interval calculation gives $6.210593495582<\rho<6.210593495584$. The improvement is over the exact formula, and gives no finite upper bound.

### Why it matters

Every truncation is unitary, so the expansion is useful for propagating a driven spin while preserving probabilities [1–3]. The radius measures how much integrated driving strength the method can handle without any restriction on the pulse shape.

### How an answer can be checked

For a finite proposed value, prove convergence for every drive below it and construct failures arbitrarily close from above or at the threshold. To prove infinity, cover every finite input length. The residual propagator estimate gives error at most $K_{N+1}$, so $K_j\to0$ suffices. Failure of this bound to vanish, failure of the Magnus series or a large finite truncation error does not prove divergence. Expert review must check the universal quantifiers and any infinite recursion or validated tail estimate.

### Sources

1. L. Bagnasacco and V. Giovannetti, [Fer expansion converges almost twice as far as Magnus for qubits](https://arxiv.org/pdf/2611.18249v1), 13 November 2026, §§II–VI, especially Eq. (62) and the open question in the conclusion.
2. L. Bagnasacco and V. Giovannetti, [Improved convergence radius of the Fer expansion for Hermitian generators](https://arxiv.org/pdf/2609.28302v2), October 2026 revision.
3. L. Bagnasacco, D. Burgarth, V. Giovannetti and K. Yuasa, [Fer expansion of driven spins: closed-form recursion and no-go theorems for termination](https://arxiv.org/pdf/2610.27979v2), 2026.
