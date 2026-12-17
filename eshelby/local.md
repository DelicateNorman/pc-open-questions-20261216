# Local rigidity at a ball for every fixed stress in the problem

**Theorem for review.** Fix the material and eigenstress in the [problem](statement.md). In a sufficiently small $C^7(S^2)$ neighborhood of the unit sphere among radial graphs, uniform interior strain implies an ellipsoid. The neighborhood may depend on the fixed data. We give no numerical radius and no assertion about arbitrary Lipschitz bodies from this argument.

We use [the field reduction](fields.md), [the shape estimate](shape.md) and [the mode estimate](modes.md), proved here. The key point is that a kernel of a first derivative need not give an actual deformation.

## Normalization

By a translation and an invertible linear map write the domain as $b+A D_h$, where $A$ is symmetric positive definite close to $I$ and
$$
 D_h=\{r\theta:0\le r<1+h(\theta)\},\qquad h_0=h_1=h_2=0.
$$
Subscripts denote orthogonal spherical harmonic components, not powers. Indeed, project the centered transformed radial error onto degrees 0 through 2. At the ball its derivative in translation $v$ and symmetric map increment $B$ is $-v\cdot\theta-\theta^TB\theta$, an isomorphism onto these nine dimensions. The finite-parameter implicit function theorem applies: radial intersection is transverse, and these nine integrals are continuously differentiable in the parameters and original radial function by implicit differentiation. The new graph tends to zero in $C^7$ as the original graph does (differentiate the radial intersection equation up to order seven). We keep the physical operator: the symbol must also change under $A$.

Suppose contrary to the claim there is a sequence of such uniform nonellipsoids tending to the sphere. Then $A\to I$, $0\ne h\to0$ in $C^7$, and translations drop out. Denote the pair of transformed fields on $D_h$ by $F_A(h)$ as in the shape estimate. They are constant, so their pullbacks to the ball are constant. Use weighted volume measure proportional to $(1-|x|^2)\,dx$ on that ball. The derivative $T_A h$ is perpendicular to constants because the input starts at degree three. By the shape and mode estimates,
$$
 \|T_A h\|_{L^2_w}\le C\|h\|_{H^3}^2,\qquad
 \|h-h_L\|_{H^{-1}}\le C\|h\|_{H^3}^2.
$$
Here $h_L$ denotes zero unless $t=1/(2L+3)$ for some integer $L\ge3$; in that case it denotes the entire degree $L$ component.

If there is no such $L$, spectral Cauchy–Schwarz gives
$\|h\|_{H^3}^2\le\|h\|_{H^{-1}}\|h\|_{H^7}$, a contradiction. In the exceptional case set $g=h-h_L$, $\epsilon=\|h_L\|_2$. Then
$$
 \|h\|_{H^3}^2 \le C_L\epsilon^2+\|g\|_{H^{-1}}\|h\|_{H^7}
 \le C_L\epsilon^2+o(1)\|h\|_{H^3}^2 .
$$
Thus $\epsilon>0$, $\|g\|_{H^{-1}}=O(\epsilon^2)$ and $\|g\|_{H^3}=o(\epsilon)$. Passing to a subsequence, $h/\epsilon\to H$ in $H^3$, $\|H\|_2=1$. By degree orthogonality and continuity on the fixed degree $L$, $T_I H=0$. Hence
$$
 H(\theta)=\operatorname{Re}(c(\theta_1+i\theta_2)^L),\qquad c\ne0 .
$$

## The second-order obstruction

For a scalar entry with multiplier $m_A(\omega)$ on the frequency sphere, apply $\partial_3^p$ at the origin in **transformed** coordinates, for an even $p\ge2$. Subtract the unperturbed ball, also uniform. The exact shell formula for this difference is
$$
 D_{A,p}\big[J_p(h)\big],\qquad
 J_p(h)=\int_1^{1+h}r^{-1-p}\,dr=h-\tfrac{p+1}{2}h^2+O(|h|^3),
$$
where $D_{A,p}f=\partial_3^p(T_A f)(0)$ for that entry. Indeed the kernel away from zero is smooth homogeneous of degree $-3$, by the potential formulas and linear change of variables. Multiplying the differentiated kernel by radial volume gives precisely this power. $D_{A,p}$ pairs with a smooth function on the sphere varying continuously in $H^1$ with $A$. Hence for $p>L-2$, using the degree bound on $T_A h_L$,
$$
 0=D_{I,p}\left[g/\epsilon^2-\tfrac{p+1}{2}H^2\right]+o(1).
$$
This replacement of $A$ by $I$ uses the bounded $H^{-1}$ norm of $g/\epsilon^2$; there is **no** requirement $A-I=O(\epsilon)$. The limit for the square follows from $H^3$ convergence and Sobolev embedding.

Write $s=\omega_3$ and $Z_j$ for the Legendre polynomial of degree $j$ with $Z_j(1)=1$. At $I$ use the entries with multipliers $s^2$ and $s^4-ts^2$ (negate both physical entries). By the [ridge formula](modes.md), up to a common nonzero factor,
$$
 D_{I,p} f=\sum_{j\ge p+2} Z_j^{(p+2)}(0)
 \int_{S^2} s^p m_I(\omega) f_j(\omega)\,d\sigma(\omega).
$$
For the first entry only degree $p+2$ contributes; for the second only $p+2,p+4$ can contribute by parity and polynomial degree. Each highest coefficient is nonzero: the top Legendre component of a monomial is nonzero and $Z_{p+4}$ has a nonzero next-to-leading coefficient. Thus imposing both entries forces both zonal projections at $p+2,p+4$ to be $o(1)$ for the argument in brackets.

Take $p=2L-4$ and $2L-2$, both greater than $L-2$. The two conclusions at degree $2L$ subtract to give zero zonal projection of $H^2$ at that degree. But its azimuthal average is $|c|^2(1-s^2)^L/2$, with a nonzero leading coefficient. This contradiction proves the theorem, including $L=3$.
