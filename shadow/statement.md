# Can a non-Clifford middle unitary improve two-sided classical shadows of full-support Pauli strings?

### Field

Quantum information — randomized measurements, classical shadows and many-body correlations

### Statement

Consider the conjecture of Nie, Zhang, Wu and Chen [1, §V]. In each shot on $k$ qubits the measurement circuit consists, in time order, of independent uniform single-qubit Clifford gates at every site, a fixed $k$-qubit unitary $U$, another independent layer of uniform single-qubit Cliffords, then computational-basis readout. The targets are Pauli strings nonidentity at **every** site of this block.

Let $\mathcal P_k=\{I,X,Y,Z\}^{\otimes k}$ be the Hermitian Pauli basis without extra phases, $\mathcal F_k=\{X,Y,Z\}^{\otimes k}$ and $\mathrm{wt}(Q)$ the number of nonidentity factors. Put

$$
 R_U(Q,P)=2^{-k}\operatorname{Tr}(QUPU^\dagger),\qquad
 S_k(U)=\sum_{P\in\mathcal F_k}\sum_{Q\in\mathcal P_k}3^{k-\mathrm{wt}(Q)}R_U(Q,P)^2.
$$

The entries are real. The canonical squared shadow norm for each target is $9^k/S_k(U)$ [1, Appendix E]. Prove or disprove that for every integer $k\ge8$ and every $U\in U(2^k)$,

$$
 S_k(U)\le s_k=
 \begin{cases}
 (3\cdot 5^k+3^k-6)/4,& k\text{ odd},\\
 (3\cdot 5^k-3^k+2)/4,& k\text{ even}.
 \end{cases}
$$

The benchmark is attained by the Clifford circuit $U_*=e^{i\pi X^{\otimes k}/4}e^{i\pi Z^{\otimes k}/4}$. Neither an ancillary system nor a change of the random layers is allowed.

### Best known result

Wu et al. [2] introduced a contractive circuit. Nie et al. [1, v2, October 2026, Theorems 2 and 4, Proposition 7] prove the optimum over Clifford middle gates for all $k$ and report certificates for the entire unitary group through seven qubits. Their two-copy relaxation already has slack at seven; they use three copies there. We found no general resolution as of 16 December 2026.

For review, our notes give strict local optimality modulo local unitaries for $k\ge7$, with the sharp transverse quadratic loss. We also give global bounds for classes of circuits including arbitrary Cliffords interleaved with at most three extra Pauli rotations at any angles. These results leave the unrestricted optimum open.

### Why it matters

The squared shadow norm sets the measurement cost of estimating many full-support correlations [1–2]. The question asks whether non-Clifford control can save shots in this fixed measurement architecture. Gains obtained by changing the architecture would answer a different question.

### How an answer can be checked

A disproof needs one size and a certified **strict** excess. For instance the supplied checker accepts circuits of gates $(aI+i b P)/\sqrt{a^2+b^2}$ with integer $a,b$ not both zero. It sums signed amplitudes before squaring and compares exact fractions. Such circuits suffice in principle by density and continuity. A proof must cover all sizes and arbitrary unitaries; neither finite-size optima nor local Hessian tests suffice.

### Sources

1. X. Nie, T. Zhang, Y. Wu and L. Chen, [Exact Clifford Optimality for Two-Sided Locally Randomized Classical Shadows](https://arxiv.org/pdf/2610.04621v2), §§II–V, Eqs. (8), (27), (E1)–(E4) and Appendix E.4.
2. Y. Wu, C. Wang, J. Yao, H. Zhai, Y.-Z. You and P. Zhang, [Contractive Unitary and Classical Shadow Tomography](https://arxiv.org/pdf/2412.01850v1), introduction and contractive circuit construction.
