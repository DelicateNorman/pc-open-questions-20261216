# Does any single-mode quantum state attain the minimum Wigner entropy without a rank or energy cap?

### Field

Quantum optics — continuous variables, nonnegative Wigner functions and entropy

### Statement

Consider one bosonic mode on $L^2(\mathbb R)$ with $\hbar=1$. Write $z=(q,p)$, let parity be $(\Pi u)(x)=u(-x)$ and set
$$
 (D(q,p)u)(x)=e^{ip(x-q/2)}u(x-q),\qquad
 W_\rho(z)=\pi^{-1}\operatorname{Tr}(\rho D(2z)\Pi).
$$
Thus the vacuum has density $\pi^{-1}e^{-q^2-p^2}$. Let $\mathcal D_+$ consist of all positive trace-class operators of trace one with $W_\rho(z)\ge0$ everywhere. Their Wigner functions integrate to one in Lebesgue measure. Define
$$
 H(W)=-\int_{\mathbb R^2} W(z)\ln W(z)\,d^2 z,\qquad
 c_*=\inf_{\rho\in\mathcal D_+}H(W_\rho).
$$
Use natural logarithms and $0\ln0=0$. The entropy can be infinite, but $W_\rho\le1/\pi$ and the vacuum gives a finite trial value.

**Does there exist $\rho_*\in\mathcal D_+$ with $H(W_{\rho_*})=c_*$?** This is the attainment question of Van Herstraeten, Cerf and Chabaud [1]. Allow infinite rank and unbounded mean photon number. No symmetry or Gaussian form is required.

### Best known result

The vacuum is not a minimizer [1]. Liang [2, Theorem 2, 14 December 2026] reports attainment with any **fixed finite** rank cap, without an energy cap. For rank caps of at least two, the restricted minimizers have infinite number-state support in every Gaussian frame. Section 7 leaves unrestricted attainment open.

Nie [3, Theorems 1.1–1.2, 12 December 2026] reports computability of the infimum and a decomposition of minimizing sequences after Gaussian changes of frame. In that representation, finitely many separated nonzero profiles would force a single profile and attainment. A procedure for converging bounds on the value need not produce a minimizing state. We found no resolution of unrestricted attainment as of 17 December 2026 UTC.

Our attached partial result for review extends the trace estimate in [2] to an infinite-dimensional auxiliary space. For the positive profile matrix with blocks $V_i V_j^*$ at distinct real labels $t_i$, under the midpoint positivity, unit mass and minimizing entropy assumptions specified in the note, splitting is impossible if some self-adjoint Hilbert–Schmidt operator $T$ satisfies
$$
 \sum_{i\ne j}\frac{\|V_i(I-T)V_j^*\|_{\rm HS}^2}{|t_i-t_j|^2}<\infty .
$$
The note proves this conditional block theorem and gives infinite-rank test data illustrating the summability condition. We do not know that the condition can always be met.

### Why it matters

The sharp entropy floor quantifies how concentrated a nonnegative Wigner density can be. Attainment asks whether a physical density operator realizes that floor, or whether one can only approach it with states that have no minimizing limit [1–3].

### How an answer can be checked

For a positive answer it suffices, for example, to prove that some minimizing sequence is precompact in trace norm after entropy-preserving Gaussian unitaries. Trace-norm convergence implies uniform Wigner convergence by the parity formula, and Fatou's lemma gives lower semicontinuity. A negative answer must exclude equality for every admissible state, including infinite-rank ones. Cutoff entropy values alone do not establish attainment, and a single escaping sequence does not establish nonattainment. Expert review must check loss of trace and interference between separated components in any compactness argument.

### Sources

1. Z. Van Herstraeten, N. J. Cerf and U. Chabaud, [Wigner-positive quantum states can have lower entropy than the vacuum](https://arxiv.org/pdf/2609.24670v1), September 2026, p. 5, Discussion and outlook.
2. Y. Liang, [Bounds on the minimum Wigner entropy and attainment under a rank constraint](https://doi.org/10.5281/zenodo.25194613), December 2026, Theorem 2, §§4–7 and Appendix D.
3. Z. Nie, [The sharp one-mode Wigner entropy bound is computable](https://github.com/GhoulRabbit/sharp-wigner-entropy/blob/f3e4343508a763045ba5b6b0ff75b38a71c1f479/paper.pdf), v1.0, December 2026, Theorem 1.2 and §§8–10.
4. [Open Quantum Problems F16](https://openquantumproblems.com/p/F16), which also lists the question of attainment.
