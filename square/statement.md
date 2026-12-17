# Is minus one the only nonzero activity allowing a finite-range additive charge for hard squares?

### Origin

Newly posed from my own research

### Field

Statistical mechanics — hard-core lattice gas, transfer matrices and local conservation laws

### Statement

A row of the square-lattice hard-core gas on a cylinder of circumference $N$ is an independent subset $x$ of the cycle $C_N$ (no two occupied sites are neighbors). Use their bit strings as an orthonormal basis of $\mathcal H_N\subset(\mathbb C^2)^{\otimes N}$. At fixed activity $z\in\mathbb C\setminus\{0\}$, take the row transfer matrix
$$
 (T_N(z))_{xy}=\mathbf 1_{\{x\cap y=\varnothing\}}z^{|y|}.
$$
Let $P_N$ be the orthogonal projection onto $\mathcal H_N$ and $S_N$ the cyclic shift by one site on the full tensor product. Fix an integer $r\ge1$ and a complex linear operator $h$ on $r$ consecutive sites, both independent of $N$. For $N>r$ and $N\ge3$ put
$$
 Q_N(h)=\left.P_N\left(\sum_{j=0}^{N-1} S_N^j(h\otimes I_{2^{N-r}})S_N^{-j}\right)P_N\right|_{\mathcal H_N}.
$$
No Hermiticity, reflection symmetry or particle-number symmetry is assumed.

**Prove or disprove:** for every $z\ne0,-1$, if $[Q_N(h),T_N(z)]=0$ for every sufficiently large $N$, then $Q_N(h)$ is scalar for every sufficiently large $N$.

Range is measured before projection. The conclusion concerns the summed operator, allowing densities that vanish upon projection or telescope. The activity and density may depend on each other. A charge only at one circumference does not suffice.

### Best known result

At $z=-1$, Fendley, Schoutens and van Eerten [1] conjectured a special cyclotomic spectrum; Jonsson [2, Theorem 3.4] proved it. Spectral information alone does not supply an additive charge of bounded range. Ortega and Peña-Ancavil [4, Theorem B] rule out certain analytic Yang–Baxter families on binary and $A_4$ alphabets. Their additional checks [5] on commuting transfer matrices built from face weights address a different class of operators. The PXP Hamiltonian studied in [6] acts with a nearest-neighbor blockade but is not this transfer matrix.

Our attached calculation for review gives two independent charges modulo scalars at $z=-1$, both of range five, related by reflection. We prove that range five is minimal there, that these span through range eight, and that **at every other nonzero complex activity there is no non-scalar charge through range eight**. We found no general answer as of 17 December 2026 UTC.

### What has been tried

Use the subset incidence matrix $Z_{xa}=\mathbf 1_{\{a\subseteq x\}}$ on allowed rows. Factoring the compatibility matrix by inclusion-exclusion converts commutation into a local linear system of width at most $r+2$, independent of $N$ once $N>2(r+2)$. At range eight exact elimination reduces 1,869 variables to nine. Selected minors have gcd $z^{45}(z+1)^6$ up to units in the specified polynomial normalization. We checked the exceptional charges directly on small cycles and by the local identity.

At any range the outermost equations eliminate leading words that both begin and end with raising operators, and likewise for lowering operators. They do not exclude words with two occupation projectors at their ends, or resolve cancellations of mixed changes. The finite ranks do not give an induction.

### Why it matters

The puzzles of hard squares at negative activity and the comparison with integrable hard hexagons [1–5] motivate asking when a local quantity can be passed unchanged through a single row. A positive answer would distinguish $-1$ from the entire physical positive axis by this test. It would not exclude nonlocal symmetries or settle every notion of integrability.

### How an answer can be checked

For a disproof give a fixed $z\ne0,-1$ and a nontrivial finite density. In the attached reduction it suffices to check a nonzero canonical coefficient vector and zero transformed residual, or non-scalarity and exact commutation on one ring with $N>2(r+2)$. The sample file at $-1$ tests the checker and is outside the disproof domain. The checker handles rational data. General algebraic data can be verified by exact number-field arithmetic. A proof must treat unbounded finite range and all allowed activities, including isolated complex values.

### Sources

1. P. Fendley, K. Schoutens and H. van Eerten, [Hard squares with negative activity](https://arxiv.org/pdf/cond-mat/0408497v1), §§2–3.
2. J. Jonsson, [Hard Squares with Negative Activity and Rhombus Tilings of the Plane](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r67), Electron. J. Combin. 13 (2006), R67, Theorem 3.4. The transfer matrix there is transposed relative to ours.
3. M. Assis et al., [Integrability vs non-integrability: Hard hexagons and hard squares compared](https://arxiv.org/pdf/1406.5566v1), (6)–(8), cylindrical transfer matrices.
4. G. Ortega and E. Peña-Ancavil, [A local Yang–Baxter obstruction for the hard-square model](https://arxiv.org/pdf/2611.06780v1), Theorem B and Remark 2.11.
5. Ortega and Peña-Ancavil, [additional computational checks](https://github.com/gabrielortegaproyectos/hard-square-yang-baxter-obstruction/blob/3c313e93c44aba26b2c014addfee2acd2647be22/CHECKS.md#transfer-matrices-commuting-with-hard-squares-not-in-arxiv-v1), section on transfer matrices commuting with hard squares.
6. H. K. Park and S. Lee, [Graph theoretical proof of nonintegrability in quantum many-body systems: Application to the PXP model](https://arxiv.org/pdf/2403.02335v4), constrained Hamiltonian and local conserved quantities.
