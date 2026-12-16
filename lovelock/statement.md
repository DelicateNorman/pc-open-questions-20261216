# Which parity-odd third-order metric field equations exist in higher dimensions?

### Field

Gravitation and mathematical physics — generally covariant field equations and differential invariants

### Statement

Classify the orientation-dependent part of the third-order Lovelock problem left open by A. Navarro and J. Navarro [1].

For each dimension $n\ge5$ and fixed signature $(r,s)$ with $r+s=n$, let $g$ be a smooth pseudo-Riemannian metric and $o$ an orientation. Consider real local rules assigning a symmetric covariant two-tensor $E(g,o)$ on every such manifold. At a point the rule is a smooth function of the metric and its derivatives through order three, defined on the **whole** bundle of these jets, including flat jets. Require

$$
E(\varphi^*g,\varphi^*o)=\varphi^*E(g,o),\qquad
\nabla^a E_{ab}(g,o)=0,\qquad
E(g,-o)=-E(g,o).
$$

Here $\varphi$ is any local diffeomorphism and $\nabla$ is the Levi-Civita connection. The divergence identity holds for every metric, without imposing any equations of motion. Do not assume polynomial dependence, a scaling law or a prescribed Lagrangian.

**Determine the dimension and give an explicit basis of this real vector space for general $n$ and signature, with a proof of completeness.** A uniform construction with a proved dimension rule is welcome. Equality of rules means equality on all jets. The problem concerns the actual differential operators, not only their highest derivative symbols. The even part is already classified by [1, Theorem A], so taking the odd part by half-difference retains the entire missing sector.

### Best known result

Navarro and Navarro [1, 15 December 2026] prove that without orientation dependence there are no additional generators at third order in any dimension. With orientation they classify dimensions through four: no odd part in dimensions one and two, the Cotton–York tensor in three, and one Euler tensor of a curvature cubic in four. Their abstract explicitly leaves higher dimensions open.

Anderson and Pohjanpelto [2, Theorems 1 and 6] give a variational reduction for third-order metric equations, including generalized Cotton terms in dimensions congruent to 3 modulo 4. This does not classify which natural Lagrangians have equations of order at most three [1, §1.4].

The accompanying notes give a proposed partial proof that the odd part vanishes in dimension five for every signature. They also give a stronger restriction on possible leading symbols in arbitrary dimension. We found no general classification as of 16 December 2026.

### Why it matters

This would identify all parity-sensitive, identically conserved local terms that a generally covariant metric equation can contain through three derivatives [1,2]. Four dimensions already show why knowing the ordinary Lovelock tensors and the three-dimensional Cotton–York example is insufficient [1, Theorem B].

### How an answer can be checked

For each proposed generator verify naturality, parity, smoothness, the order after cancellations, and the divergence identity for arbitrary jets. Prove independence and a matching upper bound. In fixed dimension one can check polynomial identities by polarization and exact linear algebra; the notes include integer rank checks and a control detecting a missing derivative constraint. The inclusion of [1, Proposition 4.4] only supplies necessary symbol conditions. A nonzero invariant alone does not demonstrate a field equation. A uniform classification requires expert proof review.

### Sources

1. A. Navarro and J. Navarro, [Lovelock's theorem at third order](https://arxiv.org/pdf/2612.24992v1), 15 December 2026, abstract, Definition 1.1, Theorems A–C, §1.4, Proposition 2.3, Definition 4.3, Proposition 4.4 and §7.
2. I. M. Anderson and J. Pohjanpelto, [Variational Principles for Natural Divergence-free Tensors in Metric Field Theories](https://arxiv.org/pdf/1202.5811v1), 2012, Theorems 1 and 6, [journal DOI](https://doi.org/10.1016/j.geomphys.2012.08.003).
