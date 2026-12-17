# Can a repeating one-site shift attain the asymptotic speed limit for exact state transfer on a chain?

### Origin

Newly posed from my own research

### Field

Quantum dynamics and photonics — coherent transport with controlled nearest-neighbor couplings

### Statement

In the single-excitation sector of an open chain with sites $0,\ldots,n$, the only Hamiltonian entries are real couplings $H_{j,j+1}=H_{j+1,j}=u_j(t)$. Take $\hbar=1$. In amplitudes $\psi_j=(-i)^j x_j$ the Schrödinger equation reads
$$
 \dot x_j=u_{j-1}x_{j-1}-u_jx_{j+1},
$$
omitting terms beyond the ends. Use real unit vectors $x$ and signed square-integrable controls on $[0,1]$. Charge length
$$
 \mathcal L(u)=\int_0^1\Big(\sum_{j=0}^{n-1}u_j(t)^2\Big)^{1/2}dt.
$$
Equivalently this is travel time after parametrizing at unit coupling norm. Put $d_n=\inf\mathcal L$ from $e_0$ to $e_n$ exactly, with $e_j$ the coordinate vectors. Concatenation gives $\ell=\lim_{n\to\infty}d_n/n=\inf_{n\ge1}d_n/n$.

Define $W$ by taking the infimum of the same length over all integers $m\ge1$, all real unit vectors $a=(a_0,\ldots,a_{m-1})$, and all controls on sites $0,\ldots,m$ taking
$$
 (a_0,\ldots,a_{m-1},0)\quad\longrightarrow\quad(0,a_0,\ldots,a_{m-1})
$$
exactly. The shape need only return at the end of a step. There is no wraparound edge. The shift in physical amplitudes includes the common phase $-i$.

**Prove or disprove $\ell=W$.** Infima need not be attained. Preparing one fixed packet, repeating the translated controls and unpacking at the end gives $\ell\le W$. Is it possible to go strictly faster by changing shape between steps?

### Best known result

Stepanenko, Chernova and Gorlach [1, Eq. (18)] fit transfer times in finite arrays. Stepanenko et al. [2] compute a translating profile on an antiperiodic ring, reporting about 1.13031 in these units. Román-Cortés et al. [3, Supplement, Eqs. (S11)–(S14)] give a general lower bound of $\pi/(2\sqrt2)$ per edge and compare to the ring calculation. The numerical agreement between long arrays and repeated packets motivates our question. Neither a stationary solution of the time-optimality equations nor a ring protocol proves equality of these two open-chain infima. We found no such theorem as of 17 December 2026 UTC.

### What has been tried

We submit for review
$$
 \frac{\pi}{2(\sqrt2-10^{-18})}\le\ell\le W<1.130308 .
$$
The first improvement is small but strict. Near saturation of the instantaneous cut bound of [3] forces almost all mass onto an adjacent pair. Clipping the cut angles over short intervals shows that this cannot sustain the extremal average speed. For the upper estimate, a seven-site packet uses three degree-seven polynomials. We certified its action by rational integration with explicit remainders and by separate ball quadrature of all six couplings.

We also get a dimension-independent correction estimate in terms of path length and endpoint error. This converts very accurate end-to-end transfer into exact transfer. It does not produce a one-site shift: at an intermediate time there need not be enough overlap with a translated copy of the previous shape. Repeating a long optimum gives a many-site period, which is not enough here.

### Why it matters

An affirmative answer would allow arbitrarily close approach to the bulk transfer speed with a single local protocol repeated along the array. A negative answer would show a cost to insisting on that architecture. In an attached application to the diffusive mixing model of Guo et al. [4], we also derive a long-time correction proportional to $\ell^2$ under an integrated stirring budget.

### How an answer can be checked

A positive solution could extract a finite translating packet of length at most $\ell+\varepsilon$ for every $\varepsilon>0$. A disproof could separate an upper bound for some $d_n/n$ from a lower bound uniform over all widths and packet shapes. The supplied checker tests a class of finite shift certificates. One finite width, or comparison to a numerically optimized profile alone, cannot settle the assertion.

### Sources

1. A. A. Stepanenko, K. S. Chernova and M. A. Gorlach, [Time-Optimal Transfer of the Quantum State in Long Qubit Arrays](https://doi.org/10.1103/mxrq-7rl4), Phys. Rev. Lett. **135**, 010803 (2025). Equation numbering from [arXiv:2501.11933v1](https://arxiv.org/pdf/2501.11933v1).
2. A. A. Stepanenko, K. S. Chernova, M. Mazanov and M. A. Gorlach, [Efficient computation of quantum time-optimal control](https://doi.org/10.1103/rsjw-pk53), Phys. Rev. A **114**, 052615 (2026), [arXiv:2511.11508v2](https://arxiv.org/pdf/2511.11508v2), Fig. 3 and supplemental translating-packet calculation.
3. E. Román-Cortés et al., [Reaching quantum speed limit in a photonic lattice](https://arxiv.org/pdf/2612.22884v1), 14 December 2026, Supplement II.B.
4. J. Guo, B. Wen, C. Seis and C. R. Doering, [Long-time behavior of optimal mixing in an advection-diffusion shell model](https://arxiv.org/pdf/2608.14346v1), 14 August 2026, §§2–4, especially Eq. (11) and Assumption 4.1.
