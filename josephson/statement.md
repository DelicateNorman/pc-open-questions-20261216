# What is the sharp finite-temperature bound on the quartic nonlinearity of a two-terminal Josephson junction?

### Field

Condensed matter — superconductivity and mesoscopic quantum transport

### Statement

Akhmerov [1, §6] asks how far the finite-temperature bound can be improved. Determine the least universal constant $A_*$ with $\alpha_r(\beta)\le A_*$ for the finite-dimensional, time-reversal-symmetric, two-terminal s-wave model below. Allow all finite sizes and all $0<\beta<\infty$. The coupling matrices are fixed when differentiating in the phase. Do not impose the short-junction approximation.

Use the conjugate-hole basis of [1, §§2.1–2.3]. Let $h$ be a Hermitian normal Hamiltonian and $L$ a map from a left/right channel space with real coordinate projections $P_L,P_R$ onto its two summands, to the normal space. Take $U,Q$ on the normal and channel spaces respectively, both identities in the spin-rotation invariant convention, or both direct sums of $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ in the spinful convention (pairs within each terminal). Require $U\bar h U^\dagger=h$ and $U\bar L=LQ$. Write
$$
\Delta(\phi)=L(P_L+\exp(i\phi)P_R)Q L^T,\qquad
H(\phi)=\begin{pmatrix}h&\Delta(\phi)\\\Delta(\phi)^\dagger&-\bar h\end{pmatrix}.
$$
This gives positive semidefinite contact pairings after undoing the time-reversal factor. Expand
$$
-\beta^{-1}\operatorname{Tr}\log[2\cosh(\beta H(\phi)/2)]
=F(0)+c_2\phi^2+c_4\phi^4+O(\phi^6),\qquad
\alpha_r=12c_4/c_2 .
$$
Require $c_2>0$. The target is the supremum over these physical data, allowing a limit of junctions if the optimum is not attained.

Equivalently [1, Eqs. (19), (28), (36), (39), (49)], at $\omega=(2m+1)\pi/\beta$, $m=0,1,\ldots$, put
$$
S=(I-2L^\dagger(\omega I+i h+LL^\dagger)^{-1}L)Q,\qquad J=P_L-P_R .
$$
For every generalized eigenvalue $\mu$ of $(J+S^\dagger J S,I+S^\dagger S)$ take $T=1-\mu^2$. If $M_p$ sums $T^p$ over all eigenvalues and frequencies, then $\alpha_r=-1+3M_2/(2M_1)$. Counting both signs doubles both moments. All frequencies must come from the same junction.

### Best known result

Akhmerov [1, October 2026, Eq. (58)] proves $\alpha_r\le7/80=0.0875$ at finite temperature. His four-site example at zero temperature refutes the earlier sign conjecture [3]. The stronger estimates near $0.028$ discussed in [1, §6] concern zero temperature. A public research log in [2] reports a thermal comparison bound near $0.08663183$; we have not independently certified that log's argument.

Our accompanying proof and exact checks, supplied for review, give
$$
0.02063885<A_*\le0.0857 .
$$
The upper estimate uses two three-frequency inequalities for the analytic scattering matrix. The lower estimate uses 24 normal orbitals at $\beta=\pi$. We found no determination of $A_*$ as of 16 December 2026.

### Why it matters

The ratio measures how the first nonlinear term compares with the junction's linear stiffness. It enters the design of weak-link superconducting qubits [1,3]. A sharp bound would quantify how much freedom finite dwell times and thermal sampling leave for a positive quartic response.

### How an answer can be checked

Give a uniform upper proof and physical junctions approaching the same constant, or an effective procedure giving certified upper and attainable lower bounds separated by any requested tolerance. For examples one can verify the symmetry conditions, use the determinant or pencil, and bound the omitted Matsubara tail. Channel sequences satisfying just the rapidity speed limit of [1] need not be realizable: the attached controls give an exact counterexample to that relaxation being sharp.

### Sources

1. A. R. Akhmerov, [Transmission representation of the Josephson free energy beyond the short-junction limit](https://arxiv.org/pdf/2610.18980v1), §§2, 4–6 and Appendix B, October 2026.
2. A. R. Akhmerov, [source code and agent logs, v1.0](https://doi.org/10.5281/zenodo.21705015), October 2026. See the rank-one family in the source code and the finite-temperature discussion in the archived ChatGPT conversation starting with filename “close-upper-bound-gap”.
3. V. Fatemi, P. Kurilovich, A. R. Akhmerov and B. van Heck, [Nonlinearity of transparent SNS weak links decreases sharply with length](https://doi.org/10.21468/SciPostPhys.18.3.091), SciPost Physics **18**, 091 (2025).
