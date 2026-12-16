# A dimension test using the Yukawa cubic

We use the notation of the [question](statement.md). Work in characteristic zero at the generic point. KS denotes [Kotlewski and Stepniczka](https://arxiv.org/pdf/2612.23426v1). Our argument uses the full-moduli and mirror hypotheses of their §§2–3. In particular the geometry includes a large complex structure limit with the classical intersection algebra of a projective mirror. All dimensions are unchanged by extending the coefficient field.

**Claim.** For $n\ge2$ the minimal number of filtered cubic generators satisfies
$$
 0\le N_3\le n-1,\qquad N_3\ne n-2\quad\text{if } n\ge 3 .
$$
In fact $N_3$ is the dimension of the center of the generic Yukawa cubic, minus one. The upper extreme holds precisely when the unital product below is associative. This leaves the possibility $1,\dots,n-3$ when $n\ge4$; the general dichotomy is not proved.

## 1. From periods to contractions

Write $V$ for the space of first-order symbols and $Q$ for the quadratic symbols of the Picard–Fuchs ideal. For logarithmic tangent directions define the symmetric cubic tensor
$$
 F(x,y,z)=\langle\Omega,\nabla_x\nabla_y\nabla_z\Omega\rangle,
$$
with the intersection pairing and Gauss–Manin connection. Here $F$ denotes a tensor, not a Hodge filtration step. Derivatives of order below three pair to zero by Griffiths transversality, so derivatives of coefficients do not affect this tensor. The connection is flat, so order does not matter. A rational change of generator $\Omega$ scales $F$ by a nonzero square. Changes of tangent basis act by congruence. We may therefore use any nonzero scalar normalization and any basis.

Let $C:\operatorname{Sym}^2 V\to V^*$ send $xy$ to $F(x,y,-)$. Then
$$
 Q=\ker C .
$$
Indeed, differentiating an order-two relation once and pairing with $\Omega$ gives the inclusion. For equality, in the symbol quotient the degree-two and degree-one pieces identify with the consecutive Hodge quotients of types $(1,2)$ and $(2,1)$ (KS Lemmas 3 and 6). The pairing between these is perfect. Differentiating the zero pairing of $\Omega$ with a second derivative identifies multiplication into degree three, up to sign and scalar, with this pairing. Thus $C$ has rank $n$, giving equality by dimensions.

There is a vector $h$ with $B=F(h,-,-)$ nonsingular. To see this without assuming smoothness of the cubic hypersurface, use the graded symbol algebra in KS §2.3. Its degrees one, two and three have dimensions $n,n,1$ and specialize in a regular frame at large complex structure to the corresponding degrees of the mirror even cohomology ring. More explicitly, the basis monomials or linear combinations in KS (2.19)–(2.21) have images holomorphic after removing $z^J$ and limiting to a basis. Reduction of products in this basis has regular coefficients, limiting on the associated graded to cup product by (2.18). Multiplication by an ample class from degree one to degree two is an isomorphism at the limit by hard Lefschetz. Its determinant thus does not vanish identically. Composing with the perfect pairing above gives the nonsingular slice. This only uses specialization of multiplication matrices; it does not assume that the number of generators stays constant at the limit.

## 2. The center formula

Recall the center of a form in the sense of Harrison (see Huang, Lu, Ye and Zhang, [§2, (2.4)–(2.5)](https://arxiv.org/pdf/2009.12014v2)):
$$
 Z(F)=\{T\in\operatorname{End}(V): F(Tx,y,z)=F(x,Ty,z)\ \forall x,y,z\}.
$$
Consider the dual of $\operatorname{Sym}^3 V/(VQ)$. Its elements are the symmetric trilinear forms $G$ vanishing on $VQ$. For each fixed $x$ the functional $G(x,-,-)$ on $\operatorname{Sym}^2 V$ vanishes on $\ker C$. Since $C$ is onto, it has the unique form $F(Tx,-,-)$, with $Tx$ linear in $x$. Symmetry is exactly the condition $T\in Z(F)$, and conversely every such $T$ works. Therefore, by KS (2.68),
$$
 N_3+1=\dim Z(F).
$$

## 3. The missing penultimate value

Define $xy=L_x y$ by $B(xy,z)=F(x,y,z)$; this commutative product has unit $h$ and every $L_x$ is self-adjoint for $B$. For $T\in Z(F)$,
$$
 B(Tx,y)=F(x,y,Th)=B(L_{Th}x,y),
$$
so $T=L_{Th}$ and evaluation at $h$ is injective. This proves $\dim Z(F)\le n$. A multiplication map $L_v$ belongs to the center exactly when it commutes with every $L_x$: moving $L_v$ between the last two arguments of $F(x,-,-)$ says precisely this by self-adjointness. Thus equality holds iff all multiplication maps commute, equivalently the product is associative (use commutativity and $x(yz)=z(xy)$).

If the maps do not all commute, choose $x,y$ with $[L_x,L_y]\ne0$. Its kernel contains $Th$ for every central $T$, since $T$ commutes with $L_x,L_y$ and $[L_x,L_y]h=0$. This commutator is skew-adjoint for the nonsingular symmetric $B$. A nonzero alternating form has rank at least two, so $\dim Z(F)\le n-2$. This proves the claim. In particular the $n=3$ dichotomy already follows without a census.

An obstruction to going further by this argument alone is the [synthetic example](synthetic.json). Its cubic polynomial is $x_0^3+6 z_0 x_1x_2x_3$, with nonzero parameter $z_0$. It has an invertible slice at $(1,1,1,1)$ but the center has dimension two: the two blocks cannot mix by the defining equality and conciseness, and the product block has scalar center by direct substitution. Its algebraic count is one, strictly intermediate for $n=4$. It is not asserted to be the Yukawa form of a toric family.
