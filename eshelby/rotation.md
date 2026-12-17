# A separate obstruction without a smallness hypothesis

**Theorem for review.** Under the hypotheses of the [problem](statement.md), center the body at its volume centroid. Suppose

1. the second moment matrix commutes with rotations about the simple stress axis (in these coordinates it is $\operatorname{diag}(b,b,c)$);
2. $t\notin(0,1)$, including either endpoint.

Uniformity then forces invariance under **all** rotations about that axis. If in addition the open body meets the axis, it must be an ellipsoid of revolution. In particular the extra intersection is automatic for convex bodies. No shape symmetry is assumed.

Use [the same potentials](fields.md) and put $L=x_1\partial_2-x_2\partial_1$. Inside the body $W$ agrees with a polynomial $Q$ of degree at most two. The distribution $f=L\chi$ is supported on the boundary and is the surface measure with density minus the normal component of $(-x_2,x_1,0)$, by the divergence theorem. Thus, using continuity of first derivatives,
$$
 \langle f,LW\rangle=\langle f,LQ\rangle=-\int_\Omega L^2Q=0 .
$$
Indeed $\int_\Omega Q(R_\theta x)\,dx$ is constant in the axial rotation angle by the centroid and second moments alone. The polynomials in the pairings can be cut off outside a neighborhood of the closed body.

The multiplier of $W$ commutes with axial rotations. Consequently
$$
 0=(2\pi)^{-3}\int_{\mathbb R^3}
 \frac{|\widehat f(\xi)|^2}{|\xi|^2}
 \left(\frac{\xi_3^2}{|\xi|^2}-t\right)d\xi .
$$
For a direct justification, convolve $\chi$ with smooth radial approximate identities of compact support. Rotational differentiation commutes with that convolution; the smooth pairings have the stated Fourier formula by Plancherel (the differentiated source has zero integral). They converge on the left by compact support of the sources, bounded total variation and local uniform convergence of the differentiated potentials. On the right $|\widehat f|/|\xi|$ belongs to $L^2$ because $f$ is the divergence of a compactly supported $L^2$ vector field. Dominated convergence applies. The weight has strict fixed sign almost everywhere, even at the endpoints. Hence $f=0$. Differentiating along the rotation group gives invariance in distributions, hence equality of the open sets, since Lipschitz domains are interiors of their closures and have positive volume in every ball about a closure point.

Now $N$ is axisymmetric and $\partial_3N$ is affine inside, so $\partial_3 N=\alpha x_3+\gamma$. In a ball centered on the axis inside the inclusion, subtract $\alpha x_3^2/2+\gamma x_3$ from $N$. The remainder depends only on the planar radius $r$ and has planar Laplacian $-1-\alpha$. Smoothness at the axis removes the possible logarithm; the remainder is $(-1-\alpha)r^2/4+$ constant. The resulting polynomial for $N$ extends throughout the connected interior by unique continuation for the harmonic difference. By the Dive–Nikliborc converse, in the bounded Lipschitz form stated in Yuan–Huang–Wang, Theorem 3.4 (reverse the sign of the potential), the inclusion is ellipsoidal. See also Kang–Milton, arXiv:math/0609374v1, §3, Theorem 3.3 and the enclosing-ellipsoid argument. With our positive kernel the interior Hessian when constant is **negative** definite: integrate any nonzero directional second derivative over the domain and apply Plancherel to obtain the negative integral of $|\widehat\chi|^2$ against the squared directional cosine, with Fourier normalization.

We have not discarded the axial intersection hypothesis in the last step. For example, a toroidal region need not meet that axis; regularity on its interior alone would not remove a radial logarithm.
