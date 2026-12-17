# How much odd viscosity guarantees global regularity on the cubic three-torus?

### Field

Fluid dynamics — odd viscosity, dispersive waves and three-dimensional Navier–Stokes regularity

### Statement

Determine the sharp threshold for the original equation in Li, Li and Sun [1, abstract and §§1,20–21]. Use their normalization with ordinary viscosity scaled to one. On $(\mathbb R/2\pi\mathbb Z)^3$ with probability Haar measure consider
$$
 \partial_t v+\mathbb P((v\cdot\nabla)v)
 =\Delta v+r\,\partial_3\operatorname{curl}v+g,\qquad v(0)=v_0 .
$$
Here $\mathbb P$ is the orthogonal Leray projector. The signed ratio $r$ of odd to ordinary viscosity is a real constant. Use real, mean-zero, divergence-free fields and
$$
 \|v\|_s^2=\sum_{k\in\mathbb Z^3\setminus\{0\}} |k|^{2s}|\widehat v_k|^2,\qquad v(x)=\sum_{k\ne0}\widehat v_k e^{ik\cdot x}.
$$
For each $\mu,\phi\ge0$ take the full independent balls $\|v_0\|_2\le\mu$, $\|g\|_2\le\phi$; $g$ is steady. With ordinary viscosity $\nu>0$, these radii correspond to original bounds $\nu\mu$ and $\nu^2\phi$ respectively.

Call $a\ge0$ sufficient if for **all** allowed pairs and **all** $|r|\ge a$ there is a unique global strong solution in $C([0,\infty);H^2)\cap L^2_{\rm loc}([0,\infty);H^3)$ with a finite common bound, depending only on $\mu,\phi,a$, on
$$
 \sup_{t\ge0}\left(\|v(t)\|_1+\|v(t)\|_2+\int_t^{t+1}\|v(s)\|_3^2\,ds\right).
$$
For zero force include smoothness at positive times and persistence of any initial $H^s$ regularity for $s\ge2$ as in [1, Theorem 1.1].

What is $R_*(\mu,\phi)=\inf\{a\ge0:a\text{ is sufficient}\}$? Is the infimum itself sufficient? The cutoff tests both signs and the entire tail. No monotonicity of individual solutions in $|r|$ is assumed.

### Best known result

Li, Li and Sun [1, November 2026, Theorems 1.1–1.3] prove finiteness, sufficient bounds including $O_{\phi,\epsilon}((1+\mu)^{9876/719+\epsilon})$ for fixed force radius and $\epsilon>0$, and sufficiency of zero on the unforced ball $\mu\le97/40$ and seven closed forced rectangles. They also give a separate bound for large forcing and a finite positive sufficient ratio in §20. They distinguish these results from a sharp PDE threshold. We found no general determination as of 17 December 2026 UTC.

Our attached partial result for review: zero is sufficient on eight closed rectangles, including $(\mu,\phi)\le(2.035,2.035)$ and $(\mu,\phi)\le(2.44,0.0002)$ componentwise. Seven enlarge the respective forced rows in [1] in both coordinates. Using the row estimate in [1, pp. 60–61; 2], a positive definite kernel gives a smaller weighted cubic coefficient, $0.4098$ instead of $0.416026$. Exact spectral inequalities then certify the regions. For arbitrary $\mu$ and $\phi<2.035$ we also show that if any coefficient allows finite-time breakdown, the largest such magnitude is attained and is the sharp edge, which in this case is not itself sufficient. We do not exhibit breakdown.

### Why it matters

Odd viscosity does no work in the energy balance but changes the wave frequencies to $\pm r k_3 |k|$ in these units [1]. A sharp threshold would distinguish how much dispersive stabilization is needed from how much a particular estimate demands.

### How an answer can be checked

Match a uniform sufficient bound with obstructions to every smaller cutoff, and address equality. If zero works no lower obstruction is needed. A numerical trajectory, failure of a sufficient inequality, or optimization of a particular proof's constants cannot by itself show that a smaller cutoff fails. A computer-assisted proof needs validated bounds on the omitted modes and control over the full time axis.

### Sources

1. J. Li, Y. Li and H.-Y. Sun, [Quantitative global regularity for Navier–Stokes equations with odd viscosity on the cubic three-torus](https://arxiv.org/pdf/2611.12862v1), 9 November 2026, abstract, §§1, 15, 19–21.
2. Authors' [OVNS-Lean formalization](https://github.com/DavetheSlayer/OVNS-Lean/tree/9bd811d918c2387b82f482ce15b7cf6df1ccf3a6), snapshot cited in [1, §1.5]. See the definitions and theorems in the linked note. Our new estimates are separate from that formalization.
