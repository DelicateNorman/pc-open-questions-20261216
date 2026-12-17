# Does a 3D elastic body against a rigid obstacle always admit a Signorini–Coulomb step at arbitrary friction?

### Field

Continuum mechanics — frictional contact and linear elasticity

### Statement

Consider the following flat-patch case of the three-dimensional incremental existence question of Ballard and Iurlano [1,2]. The pressure is unknown. The law is local and there is only **one** time step.

Let $\Omega\subset\mathbb R^3$ be a bounded connected smooth domain. Its boundary contains a planar open neighborhood of the closed unit disk $\overline D$ identified with a subset of the plane $z=0$, with body locally in $z>0$. Clamp a relatively open boundary part $\Gamma_U$ of positive area with smooth edge at positive distance from $\overline D$. The open disk $D$ is the candidate contact patch and the remaining boundary outside the closures is $\Gamma_T$.

Take homogeneous isotropic Lamé constants $\mu>0$, $3\lambda+2\mu>0$ and a finite constant friction coefficient $f\ge0$. For $v\in V=\{v\in H^1(\Omega;\mathbb R^3):v|_{\Gamma_U}=0\}$ write $v_n,v_t$ for the outward scalar normal and planar tangential traces on $D$. Put $\varepsilon(v)=(\nabla v+\nabla v^T)/2$, $\sigma(v)=2\mu\varepsilon(v)+\lambda(\operatorname{div}v)I$,
$$
 a_{\rm el}(u,v)=\int_\Omega\sigma(u):\varepsilon(v),\qquad
 \ell(v)=\int_\Omega F\cdot v+\int_{\Gamma_T} T\cdot v,
$$
with arbitrary square-integrable body force $F$ and traction $T$. Let $X=H^{1/2}(D)$, $g\in X$ a signed gap datum and $w\in X^2$ the reference tangential displacement.

For **every** such choice, must there exist a pressure $p\in X^*$ nonnegative on nonnegative functions and a displacement $u\in V$ satisfying
$$
 u=\arg\min_{v\in V}\left\{\tfrac12 a_{\rm el}(v,v)-\ell(v)+\langle p,v_n\rangle+f\langle p,|v_t-w|\rangle\right\},
$$
$$
 u_n\le g\ \text{a.e.},\qquad \langle p,g-u_n\rangle=0?
$$
The minimization freezes the same $p$ that enforces contact; $|\,\cdot\,|$ is Euclidean length. The scalar normal traction is $-p$. No uniqueness or time-continuous evolution is requested.

### Best known result

Ballard and Iurlano prove arbitrary-friction incremental existence for isotropic **two-dimensional** bodies [1, 2024, Theorem 2.13]. Their subsequent preprint [2, §2.2 after Theorem 2.3] identifies large-friction existence in higher dimensions as unresolved; [3] imposes smallness. See also the 2026 revision of [1], Remark 2.19. An October 2026 unrefereed manuscript [4, Theorems 2.2 and 5.2] gives a concentration obstruction to a general weak-product argument and reports existence on matched two-body interfaces. The rigid obstacle here has no second elastic response to cancel the coupling.

In the attached partial results for review, set $d=(\lambda+2\mu)/\mu$. We obtain existence for $f<\sqrt3\,d$, and with geometry, clamp and data invariant under rotations about the disk axis (vectors transform equivariantly) for $f<2S d$, where
$$
 S=\frac{\Gamma(1/4)^2}{8\Gamma(3/4)^2}\simeq 1.0942198076 .
$$
These are sufficient bounds. The sharpness calculation concerns an estimate on radial pressures and dominated tangential tractions, not a threshold for contact existence. We found no resolution for arbitrary $f$ as of 17 December 2026 UTC.

### Why it matters

The issue is whether ordinary elastic equilibrium, nonpenetration and dry friction can always be satisfied together even in one displacement step. This underlies incremental models of slow sliding [1,2].

### How an answer can be checked

A proof must handle the coupled pressure and displacement, including possible concentration at the rim or in the interior. A disproof must specify admissible fixed data and exclude all solution pairs. Loss of compactness for unrelated tractions or failure of a discretization is insufficient. The attached programs check constants, boundary symbols and manufactured solutions; the continuum implication requires proof review.

### Sources

1. P. Ballard and F. Iurlano, [Existence results for the time-incremental elastic contact problem with Coulomb friction in 2D](https://doi.org/10.1142/S0218202524500477), 2024; [revised preprint](https://arxiv.org/pdf/2303.16298v2), January 2026, §1 and §2.
2. P. Ballard and F. Iurlano, [Transition from Continuous to Jumping Solutions in 2D Quasi-static Elastic Contact Problems with Coulomb Friction](https://arxiv.org/pdf/2508.04863v1), August 2025, §§1.3 and 2.2, especially pp. 10–11.
3. C. Eck and J. Jarušek, [Existence results for the static contact problem with Coulomb friction](https://doi.org/10.1142/S0218202598000196), 1998.
4. Anonymous, [Cross-compliance compactness in three-dimensional frictional contact](https://doi.org/10.5281/zenodo.23171696), v2.1, 5 October 2026, §§2, 4–5.
