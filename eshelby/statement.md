# Can a nonellipsoidal inclusion have uniform strain under one eigenstress with a double eigenvalue?

### Field

Solid mechanics — linear elasticity, inverse inclusion problems, the strong Eshelby conjecture

### Statement

Resolve the remaining eigenstress case of the three-dimensional strong Eshelby problem [1, §3; 2, EL01-R1].

Let $\Omega\subset\mathbb R^3$ be a bounded, connected open set with Lipschitz boundary. Use an infinite homogeneous isotropic linear elastic solid with the **same** tensor inside and outside, perfect bonding, and no remote load. Fix $\mu>0$, $3\lambda+2\mu>0$ and one constant eigenstress
$$
 S=aI+d\,e e^T,\qquad |e|=1,\qquad a,d\in\mathbb R,\quad d\ne0 .
$$
This is the stress tensor corresponding to the prescribed transformation strain, not the total stress after equilibration. Let $u$ be the decaying finite-energy displacement ($u\in L^6$, $\nabla u\in L^2$) solving, in distributions on the whole space,
$$
 \operatorname{div}\big(2\mu\varepsilon(u)+\lambda(\operatorname{div}u)I-\chi_\Omega S\big)=0,
 \qquad \varepsilon(u)=(\nabla u+\nabla u^T)/2 .
$$

If $\varepsilon(u)$ is a constant matrix almost everywhere in $\Omega$, must $\Omega$ be an ellipsoid? Prove this for every such choice of data or give one counterexample. The unknown interior matrix need not be prescribed or matched to an ellipsoid. Only **one** fixed material and **one** loading are tested on the proposed body. Do not assume convexity, simple connectivity or a sign on the two stress eigenvalues.

### Best known result

Ellipsoids give uniformity [1,3]. In the eigenstress formulation, Yuan, Huang and Wang [1, 2023; preprint Proposition 3.1 and Theorems 3.1–3.3] give a necessary condition for convex inclusions and constrained converses, including simultaneous uniformity for two independent material tensors and an ellipsoid-matched interior field under further hypotheses. The two-loading and interior-strain eigenvalue theorems of Ammari et al. [4, Theorems 1.1–1.2] concern their transmission problem; the repeated eigenvalue here belongs to $S$. The November 2026 status review [2] identifies this single-material question as unresolved. The recent quantitative estimate of Ni [5] uses purely dilatational eigenstrain. We found no full resolution as of 17 December 2026 UTC.

Our linked partial results for review use $t=a\mu/((\lambda+\mu)d)$. For each fixed choice of the data, we prove rigidity in a sufficiently small $C^7$ radial neighborhood of a sphere. When $t=1/(2L+3)$ for integer $L\ge3$, a nonellipsoidal mode passes the first-order test at the sphere; we rule it out at second order. Near any fixed nondegenerate ellipsoid the argument gives rigidity except possibly for a countable set of ratios in $(0,1)$ with no accumulation away from zero. Separately, without smallness, if $t\notin(0,1)$ and the centered second moment matrix is invariant under rotations about $e$, the body must share this axial symmetry; if its interior meets that axis through the centroid, it is ellipsoidal. These restrictions leave the general question open.

### Why it matters

An ellipsoidal region undergoing a uniform transformation has a uniform internal strain [3]. The converse would tell us whether observing that response in a single transformation determines the shape class, rather than requiring several independent tests [1,2,4].

### How an answer can be checked

A proof must cover the full domain class and the displayed quantifiers. A counterexample must specify the material, stress and geometry, prove nonellipsoidality, and certify the whole-space weak equation, energy condition and exact uniformity throughout the interior. The attached equivalent potential tests allow verification without fitting an unknown ellipsoid. A finite sample of interior points or a linearized perturbation does not suffice. Expert proof review or formal verification is needed; the programs below test identities and obstruction coefficients, not general shapes.

### Sources

1. T. Y. Yuan, K. F. Huang and J. X. Wang, [A constrained proof of the strong version of the Eshelby conjecture for three-dimensional isotropic media](https://doi.org/10.1007/s10409-023-22064-x), 2023. Equation and theorem numbers here refer to the [preprint](https://arxiv.org/pdf/2203.00365v1), §§2–3.
2. Open Problems in Mechanics, [EL01-R1, single-loading rigidity](https://github.com/GenerativeMechanicsLab/mechanics-open-problems/blob/7b773d8b5265d6f161164171253ff8a379ed1ac6/content/problems/EL01.json), version 2.0, 10 November 2026. Literature status record.
3. J. D. Eshelby, [The determination of the elastic field of an ellipsoidal inclusion, and related problems](https://doi.org/10.1098/rspa.1957.0133), 1957.
4. H. Ammari et al., [Progress on the strong Eshelby's conjecture and extremal structures for the elastic moment tensor](https://doi.org/10.1016/j.matpur.2010.01.003), 2010, [preprint](https://arxiv.org/pdf/0909.1969v1).
5. B. Ni, [Quantitative Eshelby stability](https://arxiv.org/pdf/2610.13400v2), 21 October 2026, especially Supplement §S2 for the coordinate method.
6. H. Kang and G. W. Milton, [Solutions to the Pólya–Szegö Conjecture and the Weak Eshelby Conjecture](https://doi.org/10.1007/s00205-007-0087-z), [preprint](https://arxiv.org/pdf/math/0609374v1), §3 for the Newtonian converse.
