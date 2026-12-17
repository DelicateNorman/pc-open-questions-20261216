# Is five the sharp Gram condition-number threshold for unique PEPS belief propagation at degree four?

### Origin

Newly posed from my own research

### Field

Quantum many-body physics — projected entangled pair states (PEPS), norm contraction and cavity messages

### Statement

Let a finite simple undirected graph have maximum degree at most four and no isolated vertices. Each edge $e$ carries a virtual space $\mathbb C^{D_e}$ with arbitrary finite $D_e\ge2$ and a fixed basis at each end. Pair the ends by $\sum_a |a\rangle|a\rangle$. At vertex $v$ take a positive definite Hermitian matrix $G_v$ on the tensor product of the incident virtual spaces. This is the local Gram matrix $T_v^\dagger T_v$ of an injective PEPS tensor; any such matrix can be used by taking $T_v=G_v^{1/2}$.

Each oriented edge $u\to v$ carries a positive semidefinite trace-one message $M_{u\to v}$ in the receiving basis. For $e=\{v,w\}$, form the unnormalized output
$$
 B_{v,w}=\operatorname{Tr}_{\partial v\setminus\{e\}}
 \left[G_v\left(I_e\otimes\bigotimes_{u\in N(v)\setminus\{w\}}M_{u\to v}\right)\right].
$$
Here $\partial v$ is the set of incident edges, $N(v)$ the neighbors, and factors are placed on their named legs. A fixed point satisfies
$$
 M_{v\to w}= B_{v,w}^{\mathsf T}/\operatorname{Tr} B_{v,w}
$$
simultaneously on every oriented edge. The transpose uses the paired bases. Write $\kappa=\max_v\lambda_{\max}(G_v)/\lambda_{\min}(G_v)$ in this representation, with no gauge optimization.

**Prove or disprove:** if $\kappa<5$, there is exactly one normalized fixed point. Two solutions must differ as message assignments for the same matrices and bases. Global convergence of an iteration is not required.

### Best known result

Midha et al. [1, Theorem 1] give existence for injective tensors and uniqueness and convergence for $\varepsilon<1/(2\Delta-1)$ at maximum degree $\Delta$, with $\varepsilon=1-1/\kappa$ after normalizing each tensor's top singular value to one. At degree four this sufficient condition is $\kappa<7/6$. Their paper and [2] discuss the broader threshold and fixed-point questions. We propose the specific constant and class above and found no resolution as of 17 December 2026 UTC.

Our attached results for review prove uniqueness and convergence up to $\kappa=1+c_*$, where $c_*$ is the root in $(3,4)$ of $c^5-40c^3-16c^2+336c+16=0$ ($1+c_*\simeq4.09668$). For maximum degree three they apply through five. For degree four we also prove uniqueness below five for product-basis diagonal matrices and a class built from local positive operator-valued measurements.

Five cannot be increased. On the complete graph on five vertices take every leg binary and every $G_v$ diagonal, with weight $1+c$ on both constant bit strings and one elsewhere. For identical diagonal messages with probability $p$ of one, the fixed equation is $(1-2p)(1-cp(1-p))=0$. This gives three solutions for every $c>4$.

### What has been tried

We bounded log-ratio changes of outputs by a difference of tilted means of a binomial random variable. Above $1+c_*$ even a single star can expand the maximum projective distance in one step, yet its fixed point is unique. We then derived a sufficient stability test along a deformation from identity tensors, using the classical covariance viewpoint of [3]. A finite determinant proof handles scalar functions of four inputs under bounded reweighting. For general matrices the linearized update needs a smaller quadratic form involving square roots of reduced states. The scalar bound alone does not supply it. Neither failure of this sufficient test nor failure of an update schedule to converge certifies multiple fixed points.

### Why it matters

A choice among different BP fixed points changes the approximate environment used in many-body calculations [1,2]. This asks whether quantum coherences can cause such ambiguity at a smaller local singular-value spread than any classical diagonal tensor.

### How an answer can be checked

A proof must cover all the stated graphs, dimensions and complex matrices. Existence follows by Brouwer, so it suffices to prove at most one assignment. A negative answer can specify a finite graph, its Gram matrices and two distinct exact normalized assignments, with certificates of positivity, strict spectral bounds and every output identity. The attached checker handles rational real and imaginary parts. Exact algebraic data, rigorous enclosures proving two disjoint solutions, or an analytic construction would also suffice. Proofs require expert or formal verification.

### Sources

1. S. Midha, Y. F. Zhang, D. Malz, D. A. Abanin and S. Gopalakrishnan, [Algorithmic locality of quantum tensor network belief propagation](https://doi.org/10.1103/cphk-zj7n), 2026, [Theorem 1, (3)–(5), Supplement S1](https://arxiv.org/pdf/2604.21919v2).
2. J. Tindall et al., [Belief Propagation for Tensor Networks: A Free Energy Perspective](https://arxiv.org/pdf/2612.13693v1), December 2026, (5)–(6), Fig. 4 and §IX.
3. Y. Watanabe and K. Fukumizu, [Loopy Belief Propagation, Bethe Free Energy and Graph Zeta Function](https://arxiv.org/pdf/1103.0605v1), 2011, §6, Theorem 23.
4. Y. Huang and P. O. Vontobel, [Graph-Cover-based Characterization of the Bethe Partition Function of Double-Edge Factor Graphs](https://arxiv.org/pdf/2506.16250v3), November 2026 version, positive matrix factors and sum-product fixed points.
