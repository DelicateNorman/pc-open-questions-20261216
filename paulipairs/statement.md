# Is every four-qubit gate in the finite Clifford hierarchy generalized semi-Clifford?

### Field

Quantum information — fault-tolerant quantum computation and the structure of quantum gates

### Statement

Settle the remaining four-qubit case of Rongbiao Thomas Wang and Bobby Zixuan Zhang's Conjecture 2 [1].

Work on $(\mathbb C^2)^{\otimes4}$ with computational basis $|x\rangle$, $x\in\mathbb F_2^4$. Write
$$
 X^a Z^b|x\rangle=(-1)^{b\cdot x}|x+a\rangle,\qquad
 \mathcal P=\{i^j X^a Z^b:a,b\in\mathbb F_2^4,\ j=0,1,2,3\}.
$$
Define $\mathcal C_1=\mathcal P$ and for integers $k\ge1$ set
$$
 \mathcal C_{k+1}=\{U\in U(16): U P U^\dagger\in\mathcal C_k\text{ for every }P\in\mathcal P\}.
$$
The Clifford group is $\mathcal C_2$. Call $U$ generalized semi-Clifford if
$$
 U=C_L\left(\sum_{x\in\mathbb F_2^4} z_x |\pi(x)\rangle\langle x|\right)C_R
$$
for some $C_L,C_R\in\mathcal C_2$, an arbitrary permutation $\pi$ of the sixteen bit strings and arbitrary complex phases $|z_x|=1$. In particular the permutation need not be affine. No ancillary qubits are allowed.

**Prove or disprove** that every $U$ in $\bigcup_{k\ge1}\mathcal C_k$ is generalized semi-Clifford. Equivalently, must every such gate take the complex span of some maximal commuting family of Paulis to another such span by conjugation [1, Lemma 2]?

### Best known result

Wang and Zhang [1, October 2026] prove the inclusion through level four on any number of qubits and at all finite levels on at most three qubits. They give counterexamples for every qubit count and exact level both at least five. On four qubits they establish the inclusion for gates defined over $\mathbb Q(i)$ up to scalar and reduce the whole question to level 4290 (Theorem 1, Proposition F.7).

Ali [2, 16 December 2026] reports a computer-assisted proof at level five and all-level results for certain controlled forms. The manuscript explicitly leaves the general case at levels six and higher open. Its Lean checks cover components; we have not independently verified the full proof or replayed its large enumerations. We found no general resolution as of 17 December 2026 UTC.

Our attached partial result for review reduces the test to **level 108**, using [1, Propositions D.4 and D.14] and adapting the cancellation method of [1, F.7]. We use at most 64 independent phase slots before imposing the equations. Commutations and the frames of pair products leave at most 15 real tangent directions. Integer minor bounds and a parity argument then allow a hypothetical counterexample with all eight generating Pauli images over $\mathbb Q(\exp(2\pi i/2^{103}))$. We do not need Ali's level-five result for this reduction. The resulting finite search is still enormous.

### Why it matters

The hierarchy organizes the corrections needed when implementing quantum gates by teleportation [1, §I]. This asks whether all its four-qubit gates admit a description by classical reversible logic and phases between changes of stabilizer basis, a structure that can fail on five qubits.

### How an answer can be checked

A positive answer needs a proof across all finite levels or a proof covering a sufficient reduction, with independent review of the reduction. A negative answer needs a finite-level witness and a proof excluding **every** pair of Clifford frames. The attached checker takes the eight generator images instead of a gate matrix. It checks the Pauli relations, tests all 2295 possible input algebras, and verifies a nested chain of commuting labels for each of the 255 nonidentity corrections. The notes explain why these certificates suffice and why, under the reduction, a counterexample would have one. No counterexample was found. Rejection of a particular file does not prove the conjecture.

### Sources

1. R. T. Wang and B. Z. Zhang, [When is the Clifford hierarchy generalized semi-Clifford?](https://arxiv.org/pdf/2610.06402v1), 5 October 2026, Conjecture 2, Theorem 1, Lemmas 2–3, Appendices C, D and F. [Companion finite checks](https://github.com/numberingeometry/clifford-hierarchy-plane-certificate).
2. S. Ali, [The four-qubit Clifford hierarchy at level five is generalized semi-Clifford](https://github.com/SohaibAli9/math-research/blob/4248178e1562259d51e4dae3dca36de25ed90f07/results/quantum-semiclifford-4q/manuscript/paper.pdf), manuscript dated here by repository commit, 16 December 2026, Main Theorem 1 and Discussion and open problems. [Scope of the verification](https://github.com/SohaibAli9/math-research/blob/4248178e1562259d51e4dae3dca36de25ed90f07/results/quantum-semiclifford-4q/README.md); [archived supporting work](https://doi.org/10.5281/zenodo.25304086).
