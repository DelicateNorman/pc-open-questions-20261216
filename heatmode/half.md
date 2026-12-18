# A clamped response on a half-layer

Fix $q=k^2>0$, $x=z-1/2$ and $l=1/2$. Let $S_\zeta$ solve the mechanical equation
$$
 A(A+\zeta)w=F,\qquad w(l)=w'(l)=0
$$
on $(0,l)$ with either even ($w'=w'''=0$) or odd ($w=w''=0$) conditions at zero. Here $\Re\zeta\ge0$. Existence and uniqueness follow by the coercive real part of the clamped fourth-order form, or by reflecting to the full interval and solving the linear boundary system. We show that $S_0$ has a strictly positive interior kernel in **both** parity classes, and
$$
 |S_\zeta F|\le S_0|F|.
$$
Indeed the comparison is strict inside for $F\ne0$ and $\zeta\ne0$.

Choose $g(x)=\cosh(kx)$ for even and $g(x)=\sinh(kx)$ for odd. Put $D=\partial_x-g'/g$. Then
$$
 A=D^*D,\qquad H=DD^*=-\partial_x^2+q-2(\log g)'',\qquad y=-Dw.
$$
For $H$ use the Dirichlet form on $H_0^1(0,l)$. Its potential is $q-2q\operatorname{sech}^2(kx)$ or $q+2q\operatorname{csch}^2(kx)$; in the latter case Hardy's inequality controls the singular term. Its lowest eigenvalue is positive: the form is $\|D^*y\|^2$ by integration and density, and a zero mode would be proportional to $1/g$, incompatible with the outer trace. The form plus a large multiple of the norm controls $H^1$, giving compact resolvent. The negative part of the even potential is therefore harmless.

For smooth forcing of the given parity, $y$ vanishes at $l$ by clamping and at 0 by parity (in the odd case $y=O(x^2)$). Factoring the differential expression gives $(g(H+\zeta)y)'=gF$. The integration constant is zero: in the even case $(H+\zeta)y$ vanishes at zero; in the odd case it is bounded there. Integrating twice gives
$$
 S_\zeta=J(H+\zeta)^{-1}I,\qquad
 (IF)(x)=\frac1{g(x)}\int_0^x g(t)F(t)\,dt,\qquad
 (Jy)(x)=g(x)\int_x^l\frac{y(t)}{g(t)}\,dt.
$$
Both integration kernels are bounded by 1 by monotonicity of $g$, so this identity extends by density to $L^2$. This factorization uses a single clamped end **after** reflection.

The heat kernel of $H$ is strictly positive in the interior for positive time. For example, use the positivity-preserving Dirichlet heat semigroup with a real potential bounded below, and bound it from below inside any compact subinterval by the Dirichlet kernel there killed at a constant upper bound on that subinterval's potential. This comparison follows by the heat equation maximum principle for truncated potentials and monotone form convergence for the singular case. Taking the Laplace transform, the interior Green kernel at zero strictly dominates in modulus the one at $\zeta\ne0$: positive real part decreases the integrand, and a nonconstant phase gives strict triangle inequality. Composing with the two triangular kernels gives the claim, as for any interior input and output the two intervening integrations have intervals of positive length.

The thermal inverse $T_\zeta=(A+\zeta)^{-1}$ with outer Dirichlet and center Neumann (even) or Dirichlet (odd) has the same strict comparison by the ordinary positive heat kernels. At zero, the derivatives with respect to $\zeta$ of $S_\zeta$ and $T_\zeta$ have strictly negative interior kernels, by the same integral with an extra factor of minus time. The Laplace integrals converge and differentiate near zero by the spectral gaps.
