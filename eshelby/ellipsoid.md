# Local result at an arbitrary fixed ellipsoid

**Theorem for review.** Fix a reference ellipsoid $b_0+A_0 B$ with $A_0$ symmetric positive definite, and the direction of the simple eigenvalue. For every fixed material and stress in the problem, except possibly at a countable set of ratios $t$ in $(0,1)$ depending only on that ellipsoid and direction, a sufficiently close $C^7$ radial graph (in reference ball coordinates) with uniform interior strain is an ellipsoid. The only possible accumulation point of this exceptional set is zero; zero itself is covered. We give a finite-dimensional test below, not a claim of bifurcation at the exceptions. For a sphere the [second-order argument](local.md) removes every exception.

Apply the normalization in the local proof in reference ball coordinates, so the new affine matrix is $A=A_0 C$ with $C$ near $I$. The [shape estimate](shape.md) works unchanged on a compact neighborhood of $A_0$ inside the positive-determinant matrices (the coercivity and Taylor bounds there only use bounded matrices and inverses). The ridge and projection calculations in [the mode proof](modes.md) apply there too. We prove a uniform lower bound of order at least $(1+j)^{-1}$ unless the stated test flags a degree at $A_0$. Then the nonresonant interpolation argument of the local proof applies with no omitted degree.

## Degree test

At $A=A_0$ and $j\ge3$, look for a nonzero real spherical harmonic $f$ of degree $j$ satisfying
$$
 \Pi_{\le j-1}(z f/D)=0,\qquad
 \Pi_{\le j}\big((z^2/D-t) f/D\big)=0 ,
 \quad z=(A^{-T}\omega)_3,\quad D=|A^{-T}\omega|^2 .
$$
Pairing the second equation with $f$ shows
$$
 t=\frac{\int z^2 f^2/D^2}{\int f^2/D}\in(0,1).
$$
Indeed $0<z^2<D$ almost everywhere. For $t=0$ the rotated raising estimate at the end of the mode proof is uniform near $A_0$ and already suffices.

There are at most **two** flagged values per degree. In fact the first kernel has dimension at most two. Even the map from degree $j$ to degree $j-1$ obtained by projecting $zf/D$ to that single degree is onto. To see this, let a solid harmonic $G$ of degree $j-1$ be in the adjoint kernel. In homogeneous variables write $zG=K+D Q$ with $K$ harmonic of degree $j$ and $Q$ homogeneous of degree $j-2$ (extend $D$ as its positive quadratic form). Such a splitting exists by the dimensions; the intersection is zero since a harmonic $D Q$ would be orthogonal to $Q$ on the sphere. Pairing $zG/D$ with $K$ gives $\int K^2/D=0$. Thus $D$ divides $zG$. This positive definite quadratic is irreducible over the reals and cannot divide the linear $z$, so divides $G$; the same orthogonality forces $G=0$. The dimension difference is two. Restricted to the first kernel, pairing the second condition with all members of that kernel gives a generalized eigenvalue problem with positive definite denominator form. Its at most two eigenvalues are only candidates; the full second projection must still vanish.

## High degrees

Write $z=v\cdot\omega$, $D=\omega^T M\omega$ with spectral bounds $m_0 I\le M\le m_1 I$, $m_0>0$. For real $\|f\|_2=1$ let $H$ be its homogeneous harmonic extension of degree $j$. Pair the first tested function with $v\cdot\nabla H$, a degree $j-1$ harmonic of norm at most $|v|\sqrt{j(2j+1)}$. Integration by parts on the sphere gives
$$
 \int \frac{zf}{D}\,v\cdot\nabla H
 =(j+\tfrac12)\int\frac{z^2 f^2}{D}
 -\frac{|v|^2}2\int\frac{f^2}{D}
 +\int\frac{z(v\cdot M\omega) f^2}{D^2}.
$$

Indeed $v\cdot\nabla H=jzf+\nabla_S z\cdot\nabla_S f$ on the sphere and $\Delta_S z=-2z$. For an exact kernel this proves the finite cutoff
$$
 t\le\frac{|v|^2(1/2+m_1/m_0)}{m_0(j+1/2)} .
$$
Use $z^2/D^2\le (z^2/D)/m_0$ and bound the last term in absolute value by $|v|^2(m_1/m_0)\int f^2/D$.

For fixed $t\ne0$, if the two projection norms could both tend to zero along degrees tending to infinity and $A\to A_0$, dividing the identity by $j$ would force $\int z^2 f^2/D\to0$. Pairing the second tested function with $f$ would then force $t=0$, impossible. On bounded degrees the required gap follows from continuity and finite-dimensional compactness unless a degree was flagged at $A_0$. This gives the asserted lower bound near $A_0$ and proves the theorem.
