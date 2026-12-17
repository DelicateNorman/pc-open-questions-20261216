# Shape estimate for the elastic tests

Use $b+A D_h$ from [the local proof](local.md) and [the two physical fields](fields.md) evaluated at $b+A x$. Denote this pair on $D_h$ by $F_A(h)$. The symbols acting on $\chi_{D_h}$ in these coordinates are
$$
 -p p_3/D,\qquad -p p^T (p_3^2/D-t)/D,\qquad p=A^{-T}\xi,\quad D=|p|^2 .
$$
The measure factor from the linear substitution cancels by Fourier inversion. Let $T_A h$ be the same operators applied to the scalar surface distribution $h\,dS$ on the unit sphere, restricted to the open ball $B$.

**Claim.** For sufficiently small $C^7$ graphs and $A$ near identity there is a map $\Phi_h:B\to D_h$ such that
$$
 \| F_A(h)\circ\Phi_h-F_A(0)-T_A h\|_{L^2(B)}
 \le C\|h\|_{H^3(S^2)}^2 .
$$
The constant is uniform for $A$ near identity, at fixed material and stress. In particular the estimate makes no assumption about the ratio of background ellipticity to residual shape error. This is a direct energy argument, inspired by the coordinate method in Ni's Supplement §S2 for a different loading.

## Energy expansion

Use $\Phi_h(x)=x+V_h(x)$ on all of space with $V_h(r\theta)=\eta(r)h(\theta)\theta$ for a fixed smooth cutoff supported in $(1/2,2)$ equal to one near 1. Then $\|DV_h\|_\infty\le C\|h\|_{H^3}$ by Sobolev embedding in two dimensions. For small norm the map is bi-Lipschitz, sends the ball to $D_h$ and is the identity outside the annulus. Write $J=A(I+DV_h)$ and $v(x)=u(b+A\Phi_h(x))$ in physical displacement components. In the space of vector fields completed from compactly supported smooth fields in the gradient norm, the weak equation is
$$
 \mathcal B_h(v,w):=
 \int_{\mathbb R^3}(\mathbb C:\operatorname{sym}(Dv J^{-1})):
 \operatorname{sym}(Dw J^{-1})\,\det J
 =
 \int_B S:\operatorname{sym}(Dw J^{-1})\,\det J=:\ell_h(w).
$$
Uniform coercivity follows from positivity on symmetric matrices, whole-space Korn (by Fourier transform) in physical coordinates and uniform comparability of gradient norms. Boundedness is immediate. The coefficients are smooth matrix functions of $DV_h$ with uniform bounds through the second derivative. In operator and dual norm respectively, both sides' operators are the sum of the value at zero, a bounded linear term in $h$, and $O(\|h\|_{H^3}^2)$ by Taylor's formula and Cauchy–Schwarz.

Let $v_0$ be the unperturbed solution and solve
$\mathcal B_0(v_1,w)=\ell'_0[h]\,(w)-\mathcal B'_0[h]\,(v_0,w)$.
Their gradient norms are $O(1)$ and $O(\|h\|_{H^3})$. Substitution of $v_0+v_1$ leaves a residual of dual norm $O(\|h\|_{H^3}^2)$; testing against the error proves the same bound in gradient norm. Multiplying by $J^{-1}$ gives an expansion of the physical gradient evaluated on the moving coordinates, with quadratic remainder in $L^2$. The same holds for the tested fields, since on the pulled-back ball $\chi=1$ and the field identities are affine in the physical gradient.

## Identifying the derivative

On each compact subset of $B$, first vary $h$ to $\tau h$ at fixed observation points. The change is an integral over a signed shell separated from the subset, with kernels smooth there. Differentiation in $\tau$ gives exactly $T_A h$ by the radial volume formula. The undisturbed fields are constant in $B$ by ellipsoidal uniformity (also directly from the plane formula in [the mode proof](modes.md): ball sections have area $\pi(1-s^2)$ for $|s|<1$). Thus the derivative of the observation-point shift contributes zero. Differentiation of the shell term is unchanged by that shift by smoothness and separation. Uniqueness of the energy derivative on all such compact subsets identifies the linear term almost everywhere in $B$. This avoids differentiating a jump across the interface at fixed spatial points. The derivative is bounded $H^3\to L^2(B)$, so the mode expansion passes from finite harmonic sums by density.
