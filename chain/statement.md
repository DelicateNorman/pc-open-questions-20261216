# Sharp growth of high frequency moments in a spin chain with exponentially decaying pair interactions

### Origin

Newly posed from my own research

### Field

Quantum statistical mechanics — operator growth in one dimension

### Statement

On the open chain $\Lambda_R=\{-R,\ldots,R\}$ of qubits, use $P=|1\rangle\langle1|$ and the bit flip $X$ in the computational basis. Set
$$
 H_R=\sum_{i<j,\ i,j\in\Lambda_R} 2^{-(j-i)}(P_iX_j+X_iP_j),\qquad
 C_{0,R}=X_0,\qquad C_{n+1,R}=[H_R,C_{n,R}].
$$
Every distance is present. Consider the even moments of the local spectral measure at infinite temperature:
$$
 \mu_{2n}=\lim_{R\to\infty} 2^{-|\Lambda_R|}\operatorname{Tr}(C_{n,R}^\dagger C_{n,R}).
$$
Take the volume limit at each fixed $n$ first. For normalization, let $E=\lim_{R\to\infty}\|H_R\|_{\rm op}/|\Lambda_R|$. Both limits exist; proofs are in the materials.

Define $T_0=2$, $T_{j+1}=2^{T_j}$ and $L(n)=\min\{j\ge0:n\le T_j\}$. Use natural logs. **Does the following sequence converge as $n\to\infty$?**
$$
 a_n=\frac{(\log 2)L(n)}{E}
 \left(\frac{\sqrt{\mu_{2n}}}{n!}\right)^{1/n}.
$$
If so, determine the limit exactly or give a characterization with certified evaluation to arbitrary precision. Otherwise prove nonconvergence. An order-of-growth result or finite-size extrapolation alone is insufficient.

### Best known result

Scandi and Alhambra [1] prove entire complex-time evolution for exponentially decaying one-dimensional pair interactions. Their singular example uses the same two-qubit matrix, but at powers-of-two distances with stretched exponential weights. See [2, 3] for growth trees and [4, 5] for Euclidean operator growth and spectral moments. We did not find an exact prefactor for the chain above.

We submit for review
$$
 1\le\liminf a_n\le\limsup a_n\le2,\qquad 1.307<E<1.310.
$$
The analogous sequence using the all-zero product state instead of normalized trace converges to 1. The operator norm in place of the normalized Hilbert–Schmidt norm gives the same asymptotics as $a_n$ up to a ratio tending to one. The materials also include a proposed spatial decay criterion extending the tree argument beyond this example.

### What has been tried

We grouped commutator histories by the tree of first visits to sites. Balancing jump lengths against the number of possible growth orders leads to $L(n)$. Summing interactions among visited sites costs up to twice the top energy, while positive vacuum histories give a lower bound using only one copy of this energy. The two extreme eigenvectors related by bit parity have zero transition matrix element for $X_0$, and two explicit three-step paths between the same Pauli strings have opposite signs. These obstruct two direct attempts to match the bounds.

### Why it matters

These moments weight high-frequency transfers of a local spin flip. The constant tests how much of the full energy difference available to a commutator survives in the thermal response. Entireness alone does not resolve this.

### How an answer can be checked

Justify the sharp asymptotics after taking the volume limit, including any cancellation estimates. The materials contain an exact checker for bounds on $E$ and independent calculations of the first four even moments, including all distances. Agreement at those orders is a calibration, not a proof of the limit.

### Sources

1. M. Scandi and Á. M. Alhambra, [Statistical Mechanics of One-Dimensional Long Range Quantum Systems: Complex Time Evolution and Transfer Operators](https://arxiv.org/pdf/2612.13803v1), December 2026, Eqs. (1), (25)–(41) and (78)–(87), Theorems 1–3.
2. G. Bouch, [Complex-time singularity and locality estimates for quantum lattice systems](https://arxiv.org/pdf/1011.1875v1), §§3, 6.
3. H. Tasaki, [Trees that can be grown in “too many” ways: Bouch’s construction and a bound for every size](https://arxiv.org/pdf/2412.16912v4), 11 September 2026, §§2–3.
4. A. Avdoshkin and A. Dymarsky, [Euclidean operator growth and quantum chaos](https://arxiv.org/pdf/1911.09672v2), §§II–III.
5. X. Cao, [A statistical mechanism for operator growth](https://arxiv.org/pdf/2012.06544v2), 10 June 2021, §§II–IV.
