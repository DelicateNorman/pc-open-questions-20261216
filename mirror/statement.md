# Can arbitrarily small Yang–Mills fields develop unbounded curvature gradients at a mixed AdS mirror?

### Origin

Newly posed from my own research

### Field

Classical gauge theory — long-time dynamics in anti-de Sitter spacetime

### Statement

On the closed unit hemisphere $M=S^3_+$ take
$$
 g=d\chi^2+\sin^2\chi\,d\Omega_2^2,\qquad 0\le\chi\le\pi/2
$$
with $d\Omega_2^2$ the round unit two-sphere metric. Use $-dt^2+g$ and orientation $dt\wedge\mathrm{vol}_g$. This is the conformal description of fixed global AdS$_4$ of unit radius: the physical metric in the interior has an extra factor $\sec^2\chi$, which leaves the spacetime Hodge star $*$ on two-forms unchanged. All norms and derivatives below use the cylinder, without gravitational backreaction.

Consider smooth $SU(2)$ connections on the trivial bundle over $[0,\infty)\times M$, smooth up to the wall on every compact time slab, with curvature $F=dA+A\wedge A$. Require
$$
 D^\mu F_{\mu\nu}=0,\qquad
 \iota_n(F+*F)=0\quad\text{at }\chi=\pi/2 ,
$$
where $n$ is the outward unit normal, $\iota$ denotes contraction and $D$ includes the metric connection and $[A,\cdot]$. Use the positive color metric $-2\operatorname{Tr}(XY)$ in the defining representation. Norms of two-forms sum squares over independent components in a time-space orthonormal frame, with **positive** signs. Define
$$
 K(t)^2=\int_M |F|^2\,dV_g,\qquad
 J(t)^2=\int_M (|D_tF|^2+|D_xF|^2+2|F|^2)\,dV_g ,
$$
where $D_x$ comprises all three spatial derivatives. Both are gauge invariant. The equations and Bianchi identity express $D_t F$ by spatial curls.

**For every $\varepsilon>0$, does there exist such a global solution with**
$$
 0<J(0)<\varepsilon,\qquad \limsup_{t\to\infty}J(t)=\infty\ ?
$$
The same solution must realize arbitrarily large values at fixed $\varepsilon$. A negative answer requires some $\varepsilon_0>0$ such that each global solution with $J(0)<\varepsilon_0$ stays bounded in $J$; the bound may depend on the solution. No symmetry is imposed.

### Best known result

Wald and Wang [1] give the mixed boundary family and conjecture well-posed, stable Yang–Mills evolution. We take one fixed mixture and pose a specific infinite-time gradient question. Global existence results such as [2, 3] address different issues from boundedness for all time. On the full Einstein cylinder there are small periodic solutions in a spherical reduction [4] and numerical studies of energy transfer in a resonant model [5]. We did not find an answer for the mirror above.

We submit for review the a priori bounds $K(t)=K(0)=K$ and
$$
 J(t)\le C\exp(C(K+K^2)t)J(0)
$$
on every smooth slab starting at zero, with a universal $C$. These bounds neither construct global solutions nor control the infinite-time supremum. Even for arbitrarily small data, $J^2$ can have strictly positive initial derivative in smooth local evolution.

### What has been tried

Direct reflection can introduce a surface source. We instead reflected $(F+*F)/\sqrt2$ and used two light-cone fluxes, adapting methods of [6–8]. The estimate grows under iteration. For Abelian fields $J$ is constant. The pure magnetic ansatz of [4, 5] forces both a constant boundary value and a vanishing normal derivative here, leaving only zero curvature for global solutions in that ansatz. Thus its resonant dynamics cannot simply be imported.

### Why it matters

The mirror conserves field energy but allows repeated interaction of returning waves. An affirmative answer would exhibit transfer to arbitrarily fine scales in a gauge-invariant norm without any finite-time singularity. A negative answer would constrain such transfer even outside symmetry reductions.

### How an answer can be checked

A growth proof must verify the full equations, constraints, boundary compatibility and smooth existence for all times, and justify a divergent sequence of lower bounds on one orbit for each requested size. A boundedness proof must control the entire time axis. The materials include a rational checker for lower bounds at specified times given certified residual and test integrals. It does not establish those input bounds or an infinite sequence. Simulations or growth for a sequence of different initial data alone do not suffice.

### Sources

1. R. M. Wald and X. Wang, [Alternative Boundary Conditions in Asymptotically Anti-de Sitter Spacetimes](https://arxiv.org/pdf/2609.10805v3), 11 November 2026, Eqs. (73), (78), (83) and §III C.
2. Y. Choquet-Bruhat, [Global solutions of Yang-Mills equations on anti-de Sitter spacetime](https://doi.org/10.1088/0264-9381/6/12/007), 1989. The abstract specifies a no-radiation condition; we do not assume it covers our mixture.
3. G. Taujanskas, [Large data decay of Yang–Mills–Higgs fields on Minkowski and de Sitter spacetimes](https://arxiv.org/pdf/1902.08519v1), 2019, §§5–6 on the full cylinder.
4. A. Chatzikaleas and J. Smulevici, [Non-linear periodic waves on the Einstein cylinder](https://arxiv.org/pdf/2201.05447v2), 2022, Eq. (1.8) and §3.3.
5. M. von Terzi, [Dynamics of the Yang-Mills field on the Einstein universe](https://inspirehep.net/literature/2746494), Vienna master's thesis, 2023, §§4.2, 8.4 and conclusions.
6. D. M. Eardley and V. Moncrief, The global existence of Yang–Mills–Higgs fields in 4-dimensional Minkowski space, [I](https://doi.org/10.1007/BF01976040) and [II](https://doi.org/10.1007/BF01976041), 1982.
7. S. Klainerman and I. Rodnianski, [A Kirchoff-Sobolev parametrix for the wave equation and applications](https://arxiv.org/pdf/math/0603009v1), §4.3.
8. S. Ghanem, [The global existence of Yang-Mills fields on curved space-times](https://arxiv.org/pdf/1312.5476v1), 2013, especially the derivative flux argument.
