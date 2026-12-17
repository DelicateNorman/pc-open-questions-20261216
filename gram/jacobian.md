# Linearization and a class with a sharp uniqueness threshold

Use the convention of the [statement](statement.md). First we derive a sufficient test at a fixed point. It is a matrix counterpart of the correlation calculations for classical BP (see Watanabe and Fukumizu, [arXiv:1103.0605](https://arxiv.org/pdf/1103.0605), §6). The metric here matters: a scalar variance alone does not give this test.

## Local geometry

At a vertex of degree $d$, write $A_i$ for its incoming messages, $B_i$ for the unnormalized outputs **before** transposition, $R=\bigotimes_i A_i$, and set
$$
 Z=\operatorname{Tr}(GR),\qquad
 \rho=R^{1/2}G R^{1/2}/Z,\qquad \rho_i=A_i^{1/2} B_i A_i^{1/2}/Z.
$$
The $\rho_i$ are the one-leg marginals. All matrices used as messages are positive definite at a fixed point. Write an incoming perturbation as $\dot A_i=A_i^{1/2} X_i A_i^{1/2}$. Since we work on rays, choose the unique scalar shift of the Hermitian score $X_i$ with $\operatorname{Tr}\rho_i X_i=0$. A trace-one tangent is recovered by subtracting its trace times $A_i$. On these scores use the real inner product
$$
 K_i(X,Y)=\operatorname{Tr}(\rho_i^{1/2}X\rho_i^{1/2}Y).
$$
It is positive definite by congruence with $\rho_i^{1/4}$.

For the output on leg $i$ write $C_i=A_i^{1/2} B_i^{1/2}/\sqrt Z=\rho_i^{1/2}U_i$ by polar decomposition, and define
$$
 Y_i=U_i B_i^{-1/2}\dot B_i B_i^{-1/2}U_i^\dagger .
$$
Since $B_i$ omits input $i$, differentiating the other factors gives, for each Hermitian test $W_i$ on that leg,
$$
 K_i(W_i,Y_i)=\frac1Z\operatorname{Tr}(A_i^{1/2}W_i A_i^{1/2}\dot B_i)
   =\sum_{j\ne i}\operatorname{Tr}(\rho\,W_i X_j).                 \tag{2}
$$
Leg operators inside a joint trace are extended by identities. Taking $W_i=I$ gives centering of $Y_i$.

At a fixed point the opposite incoming message is proportional to $B_i^{\mathsf T}$ and the opposite untransposed output to $A_i^{\mathsf T}$. Thus the opposite marginal is $(C_i^\dagger C_i)^{\mathsf T}=(U_i^\dagger\rho_i U_i)^{\mathsf T}$. The opposite incoming score for this update is $(U_i^\dagger Y_i U_i)^{\mathsf T}$ modulo scalars, already centered with respect to that marginal. This transports $K_i$ isometrically, by unitary conjugation and transposition. The derivative of trace normalization only adds a scalar to a score.

Consequently the global linearization is a direct sum of the self-adjoint maps (2) followed by an isometry reordering the legs. A sufficient condition for its spectral radius to be below one is that at every vertex and for every nonzero tuple of centered scores,
$$
 \left|\sum_{i\ne j}\operatorname{Tr}(\rho X_i X_j)\right|
    <\sum_i K_i(X_i,X_i).                                        \tag{3}
$$
This follows from the Rayleigh quotient and finite dimension. It is only sufficient; violating it would not by itself disprove uniqueness.

If this test holds at **every** fixed point along the path from $G_v=I$ to the desired tensors, the number of fixed points stays one. Indeed the Jacobian of the residual is invertible there. By the implicit function theorem each fixed point is isolated and continues uniquely near that parameter. The fixed-point set is compact in the product of the closed parameter interval and the compact message space, all fixed points lying in the interior of the trace-one cones. Thus each fiber is finite and no additional solutions can appear arbitrarily close to a parameter outside those local continuations (take a convergent subsequence). The count is locally constant and at the identity the map is constant.

## Product measurements with bounded weights

Suppose at every vertex, after an overall rescaling if needed,
$$
 G=\sum_{x_1,\ldots,x_d} w(x)\bigotimes_i E_{i,x_i},
 \qquad E_{i,a}\succeq0,\qquad\sum_a E_{i,a}=I,\qquad
 1\le w(x)<5 .                                                   \tag{4}
$$
The outcome sets are finite. No commutation within each measurement or alignment of bases at neighboring vertices is assumed. The class includes arbitrary locally product-basis diagonal Gram matrices with condition number below five. The property persists along $(1-t)I+tG$ by interpolating the weights.

Remove zero effects. Put $p_i(a)=\operatorname{Tr}(A_i E_{i,a})$ and $\tau_{i,a}=A_i^{1/2}E_{i,a}A_i^{1/2}/p_i(a)$. Then $\rho$ is a mixture of product states $\bigotimes_i \tau_{i,x_i}$ with law $Q(x)\propto w(x)\prod_i p_i(x_i)$ of full support. The functions $f_i(a)=\operatorname{Tr}(\tau_{i,a} X_i)$ are centered under $Q$ and
$$
 \operatorname{Tr}(\rho X_i X_j)=\mathbb E_Q f_i f_j\quad(i\ne j).
$$
The [four-variable bound](covariance.md) gives
$$
 \left|\sum_{i\ne j}\mathbb E_Q f_i f_j\right|<\sum_i \mathbb E_Q f_i^2
$$
if any function is nonzero. The strict lower side follows since the sum of separate functions cannot be constant on the full product unless all are constant.

It remains to show that the classical variances above are small enough. Drop the leg index and write $\omega=\rho_i=\sum_a q_a\tau_a$ for the marginal, with $q_a$ the corresponding marginal probabilities under $Q$. Then $F_a=q_a\omega^{-1/2}\tau_a\omega^{-1/2}$ sum to the identity. Solve
$$
 (L\omega+\omega L)/2=\omega^{1/2}X\omega^{1/2}
$$
for Hermitian $L$ (the eigenvalues $s_j$ of $\omega$ are positive). By Hilbert–Schmidt Cauchy–Schwarz applied to $F_a^{1/2}\omega^{1/2}$ and $F_a^{1/2} L\omega^{1/2}$,
$$
 q_a^2 f(a)^2=(\operatorname{Re}\operatorname{Tr} F_a L\omega)^2
     \le q_a\operatorname{Tr} F_a L\omega L .
$$
Divide by $q_a$ and sum. In the eigenbasis of $\omega$ this yields
$$
 \sum q_a f(a)^2\le\operatorname{Tr}(\omega L^2)
 =\sum_{j,k}\frac{2s_js_k}{s_j+s_k}|X_{jk}|^2
 \le\sum_{j,k}\sqrt{s_js_k}|X_{jk}|^2=K_i(X,X).
$$
In the equality we combined the two orders of each pair. This proves (3), including when all the functions vanish, since the metric is strictly positive on a nonzero tuple. Thus (4) guarantees uniqueness and local linear stability on every graph of maximum degree four. We do not deduce global convergence of the undamped iteration in this larger interval.

## Remaining gap

A Gram condition number below five does not guarantee (4). For example $I+3|\Omega\rangle\langle\Omega|$ on two qubits, $\Omega=(|00\rangle+|11\rangle)/\sqrt2$, has condition number four, but partial transpose has eigenvalue $1-3/2<0$ on the antisymmetric vector. Every (4) has positive partial transpose. Tensoring with identities gives a four-leg example. This only separates input classes.

Diagonalizing the scores in (3) always gives a classical joint law tilted by a bounded factor relative to the diagonals of the product input. But that argument gives the ordinary marginal second moment $\operatorname{Tr}\rho_i X_i^2$ on the right, **larger** than the needed $K_i(X_i,X_i)$ in general. The gap equals $\tfrac12\sum_{j,k}(\sqrt{s_j}-\sqrt{s_k})^2|(X_i)_{jk}|^2$. This is why the classical inequality alone has not settled the question.
