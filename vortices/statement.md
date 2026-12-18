# Do equal planar point vortices have a rotationally symmetric time average for almost every initial configuration?

### Field

Mathematical fluid dynamics — point vortices and Hamiltonian dynamics

### Statement

Resolve the remaining cases of Conjecture 1.1 of Emanuele Caglioti and Marco Cecchini [1]. For any integer $N\ge4$, take $N$ labeled vortices of unit positive circulation in the plane. Write the positions as complex numbers and use
$$
 \dot z_j=\frac{i}{2\pi}\sum_{k\ne j}\frac1{\bar z_j-\bar z_k}
 \quad (1\le j\le N).
$$
Take initial data from normalized Euclidean surface measure on the centered sphere
$$
 \Gamma_N=\left\{z\in\mathbb C^N:\ \sum_j z_j=0,\quad \frac1N\sum_j |z_j|^2=1\right\}.
$$
Omit the null set with coincident points. There are no later collisions: the squared radius and the positive product of pair distances are conserved.

**Prove or disprove:** for every such $N$, for almost every initial configuration, the probability measures
$$
 \mu_T=\frac1{NT}\sum_{j=1}^N\int_0^T\delta_{z_j(t)}\,dt
$$
converge weakly as $T\to\infty$ to a measure invariant under every rotation about zero. Here $\delta_w$ is unit mass at $w$ and weak convergence tests bounded continuous functions on the plane. The limiting measure may depend on the initial configuration. This asks about individual trajectories at fixed $N$, before any ensemble average. A counterexample must establish failure on a set of positive surface measure for at least one $N$.

### Best known result

Caglioti and Cecchini [1, v2, 23 November 2026] prove the three-vortex result (Theorem 3.1, equivalent by scaling) and give an argument on the centrally symmetric four-vortex submanifold (Remark 5.1). They develop a conditional reduction using a rotation angle in §4 and discuss hierarchical pairs in §5.2. See also [2–4] for quasiperiodic motions and long but finite stability times. These do not give an almost-everywhere result on the full sphere for $N\ge4$.

Almost sure existence of the limit follows from measure preservation and Birkhoff. Radiality would force the quadrupole $Q=\lim_{T\to\infty}\int w^2\,d\mu_T(w)$ to vanish almost surely. We submit for review
$$
 \mathbb E_{\Gamma_N}|Q|^2<\frac{2}{7N},
 \qquad \mathbb E_{\Gamma_4}|Q|^2<\frac{3}{125}.
$$
For comparison the instantaneous quadrupole has mean square $2/N$. We also give a positive angular speed on a finite cover, a criterion for all moments, and a proof on full-dimensional nonresonant invariant tori. None excludes persistent angular bias on a positive-measure family of orbits.

### Why it matters

A rotating ensemble need not erase directional memory along a single trajectory. The conjecture tests whether rotational symmetry is recovered in the long-time vorticity of a finite Hamiltonian fluid model, even in regimes where the shape dynamics is not known to be ergodic [1].

### How an answer can be checked

A proof must cover almost all initial data, not just a symmetric submanifold, stable clusters or selected tori. Equivalently the mean square of the limiting moment of $w^a\bar w^b$ must vanish for all distinct nonnegative integers $a,b$. The materials reduce each such vanishing claim to arbitrarily small polynomial residuals with exact rational checks. They include a verifier and independent calculation for a nonzero upper bound on one moment. A positive lower bound on the actual mean square for any off-diagonal moment would suffice for a refutation. Finite trajectories or a lower bound on one trial residual would not.

### Sources

1. E. Caglioti and M. Cecchini, [Stroboscopic Ergodic Averages and Radial Symmetry in the Vortex Model](https://arxiv.org/pdf/2607.00721v2), 23 November 2026, Eq. (1.3) with total circulation $N$, Conjecture 1.1, Theorem 3.1, §§4–5 and Appendix B.
2. K. M. Khanin, [Quasi-periodic motions of vortex systems](https://doi.org/10.1016/0167-2789(82)90067-7), Physica D 4 (1982), 261–269.
3. X. Xiong and Q. Liu, [Explicit nondegeneracy conditions of KAM tori for the planar N-point vortex systems](https://doi.org/10.1063/5.0138452), Journal of Mathematical Physics 64 (2023), 062701.
4. S. Ibrahim and S. Shen, [Long-time stability of hierarchical point vortex configurations](https://arxiv.org/pdf/2609.23719v1), 20 September 2026, especially the distinction from KAM theory in the introduction.
