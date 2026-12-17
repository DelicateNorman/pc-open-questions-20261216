# Strict growth at arbitrarily small size

The energy $K^2$ is conserved. In a fixed Abelian subalgebra the entire $J^2$ is conserved too by the wave energy identity. Here is a family ruling out that second identity in general. We prove only a statement near the initial slice.

Use stereographic coordinates $x\in\mathbb R^3$, $|x|\le 1$, with pole of the hemisphere at $x=0$ and $g=w^2 dx^2$, $w=2/(1+|x|^2)$. Identify colors with $\mathbb R^3$ with bracket given by cross product and orthonormal basis $-i\sigma_a/2$ for Pauli matrices $\sigma_a$, using $-2\operatorname{Tr}(XY)$. In temporal gauge prescribe
$$
 A_i=0,\qquad E_i=f(|x|^2)\,x\times e_i ,
$$
where $e_i$ are standard basis vectors and $f$ is nonnegative, smooth, not identically zero on $[0,1]$, supported in $[0,1/4]$ there. Then $B=0$ initially, and Gauss holds because $\sum_i\partial_i(w E_i)=0$. All boundary compatibilities hold by the support gap. For a short time use ordinary smooth Cauchy evolution away from the wall, zero near the wall by finite propagation. One can, for example, extend by zero to the full cylinder (see Taujanskas, Theorem 6.1, with zero Higgs field; pass to temporal gauge by an ODE). Scaling $f$ down gives arbitrarily small $J(0)$.

Calculate on the original hemisphere using $F$ itself for the wave identity (so replace $G,R$ by $F,F$). At time zero $D_t E=0$ and $D_t F_{ij}=\nabla_i E_j-\nabla_j E_i$. The quadratic wave source has spatial components $2[E_i,E_j]$ in an orthonormal frame. Pairing with $D_t F$ gives twice the contribution of the derivative commutator in [the energy identity](cones.md). Thus, returning to coordinate indices,
$$
 \left.\tfrac12 \frac{d}{dt}J^2\right|_0
 =3\int w^{-1}\sum_{i,j}\langle[E_i,E_j],\partial_i E_j\rangle\,d^3x
 =6\int w^{-1}|x|^2 f(|x|^2)^3\,d^3x>0 .
$$
The Christoffel symbols drop out by antisymmetry. Derivatives of $f$ give zero by color orthogonality, and $(x\times e_i)\times(x\times e_j)=(x\cdot(e_i\times e_j))x$.

Independently, put $S_{ij}=\nabla_iE_j-\nabla_jE_i$. Directly differentiating the first-order equations at zero time gives $D_t^2 E_j=\nabla^i S_{ij}$ and $D_t^2 F_{ij}=2[E_i,E_j]$. In the derivative of half the squared norm, the $D_t E$ term thus contributes zero, the spatial $F_{ij}$ time derivative contributes the pairing with $2[E_i,E_j]$, the spatial gradient of $E$ contributes the commutator, and all remaining terms vanish. This recovers the factor three without a wave equation.

For a flat-space sign test, replace the connection variation $\partial_t A=E$ by zero in the formal differentiation. This removes both commutator terms and predicts no increase. Such a computation describes a frozen linear connection, not the nonlinear evolution. The example does **not** claim a long-time cascade.
