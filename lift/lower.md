# An invariant-projection lower bound

Use a fixed point in [upper.md](upper.md) and denote its Bethe value by $b$. Put $R_v=(\bigotimes m_{v,e})/Z_v$ and $\rho_v=R_v^{1/2}G_vR_v^{1/2}$, a trace-one positive definite state. If $M,N$ are the two incoming messages on edge $e$, the reduced states on its legs are
$$
 M^{1/2}N^{\mathsf T}M^{1/2}/Z_e,\quad N^{1/2}M^{\mathsf T}N^{1/2}/Z_e.
$$
The normalized bond vector $\sqrt{Z_e}(M^{-1/2}\otimes N^{-1/2})|\Omega_e\rangle$ (normalized here for the Bethe ratio, not to unit norm) has reductions equal to the inverses of these matrices. By Schmidt decomposition choose bases giving both reduced states the same positive diagonal $\sigma_e$ of trace one, and making the bond vector $(\sigma_e^{-1/2}\otimes I)|\Omega_e\rangle$. With $\rho=\bigotimes_v\rho_v$ in these bases and $F=\bigotimes_e(\sigma_e^{-1/2}\otimes I)$ in arbitrary fixed edge orientations, the ratio is
$$
 Z_n/b^n=\operatorname{Tr}(\rho^{\otimes n}F^{\otimes n} A_n F^{\otimes n}),                    \tag{5}
$$
reordering legs throughout. Indeed pulling the inverse factors onto the bonds accounts for all vertex and edge scales, and the same change is used at every copy.

## A single edge

Let $H=(\mathbb C^D)^{\otimes n}$. Identify the two sets of $n$ legs with matrices on $H$ by vectorization. The averaged operator $A_{e,n}$ is the frame operator of permutation matrices under uniform averaging. The orthogonal projector $P_{e,n}$ onto their span is the Haar average of $U^{\otimes n}\otimes\overline U^{\otimes n}$ by Schur–Weyl duality. Put $L=(\sigma^{1/2})^{\otimes n}\otimes I$ on these paired legs. We have
$$
 P_{e,n}L^2P_{e,n}\preceq A_{e,n}.                                 \tag{6}
$$
Indeed write $H=\bigoplus_\lambda \mathbb C^{d_\lambda}\otimes V_\lambda$ as a permutation representation, where the irreducibles $V_\lambda$ are inequivalent and have dimensions $r_\lambda$. The span is $\bigoplus_\lambda I_{d_\lambda}\otimes\operatorname{End}(V_\lambda)$. By Schur orthogonality the frame has eigenvalue $d_\lambda/r_\lambda$ there: the basis $I_{d_\lambda}/\sqrt{d_\lambda}$ tensored with matrix units has coefficients $\sqrt{d_\lambda}$ times the irreducible matrix entries. The left multiplier $\sigma^{\otimes n}$ commutes with permutations, so has blocks $S_\lambda\otimes I_{r_\lambda}$ with $\sum r_\lambda\operatorname{Tr} S_\lambda=1$. Compression of left multiplication to the span thus acts by $\operatorname{Tr} S_\lambda/d_\lambda\le1/(r_\lambda d_\lambda)$. Both operators vanish on the orthogonal complement.

## An integral criterion

Let $P_n$ be the tensor product of these projectors and $Q_n=F^{\otimes n}P_n(F^{-1})^{\otimes n}$. Tensor (6) and conjugate by $F^{\otimes n}$ to see $Q_nQ_n^\dagger\preceq F^{\otimes n}A_n F^{\otimes n}$. Therefore
$$
 Z_n/b^n\ge \left|\operatorname{Tr}(\rho^{\otimes n}Q_n)\right|^2
   =\left|\int g(U)^n\,dU\right|^2,\qquad
 g(U)=\operatorname{Tr}(\rho F \mathcal U F^{-1}),\quad
 \mathcal U=\bigotimes_e (U_e\otimes\overline{U_e}).
$$
The inequality uses Cauchy–Schwarz for a state. The integral uses normalized Haar measures. Scalars cancel on each edge, so the group is a product of projective unitary groups. Its identity has $g=1$ and zero first derivative: the two marginals match and the diagonal filters commute with them.

Suppose $|g|<1$ away from the identity in this quotient, and $-\operatorname{Re} g''(I)$ is positive definite in real local coordinates. Inversion sends $g$ to its complex conjugate if $F$ commutes with $\rho$; this symmetry is not required. For group dimension $h$, the integral is then asymptotic to a nonzero constant times $n^{-h/2}$. Indeed outside a small chart it is exponentially small. Inside, expand $\log g=-x^{\mathsf T}H x/2+O(|x|^3)$, with $\operatorname{Re}H>0$. Under $x=y/\sqrt n$ the integrand is dominated by a Gaussian. Its limiting integral is nonzero: whiten the real quadratic form and orthogonally diagonalize the remaining real symmetric imaginary part, leaving one-dimensional complex Gaussians with positive real quadratic coefficients. Haar density is smooth and positive. Thus $\liminf Z_n^{1/n}\ge b$.

Both hypotheses hold when every $\sigma_e=I/D_e$. Then $F$ is scalar, and a full-rank state has a unitary expectation of modulus one only for a scalar unitary (equality in Cauchy–Schwarz). Here this requires each factor scalar, the quotient identity. A nonzero traceless Hermitian infinitesimal generator tuple gives a nonzero total generator $H_0$ by tracing out all but one leg; the negative second derivative along that direction is $\operatorname{Tr}(\rho H_0^2)>0$. More generally $[F,\rho]=0$ suffices. If a maximizing fixed point has the integral property, (5)–(6) and the upper theorem give convergence to the maximum.
