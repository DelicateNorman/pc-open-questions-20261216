# Three single modes and a missing edge

## One mode per party, including complex wavefunctions

Let $a_i=\sqrt{\det V_{ii}}\ge1$. The three $a_i-1$ satisfy triangle inequalities (Eisert–Tyc–Rudolph–Sanders [4], Corollary 2). We show the proposed sharp result holds here.

Use the position-space Fourier determinant of [2, (19)] with complex symmetric precision $W=R+iL$. Write $f(z_1,z_2,z_3)$ for $\det((W+U^\dagger\bar W U)/2)/\det R$ with $U=\mathrm{diag}(z_1,z_2,z_3)$ on the unit circle. In every determinant monomial, each phase occurs at most once from its column and its inverse at most once from its row. Exponents sum to zero. With three single modes the only possible nonconstant terms are $z_i/z_j$, and simultaneous inversion transposes the matrix. Thus $f$ is a constant plus three multiples of $\cos(\theta_i-\theta_j)$ where $z_i=e^{i\theta_i}$. The zero-phase value is one. At the three distinct cube roots all three cosines are $-1/2$; for the single-party cuts two are $-1/2$ and one is one. Therefore
$$
 F=1+\tfrac12\sum_i (f_i-1).
$$
The same counting as in [replica.md](replica.md) gives $e^{12G}=F^2/\prod_i f_i$ and $f_i=1/p_i$. Local Williamson form is thermal with geometric ratio $(a_i-1)/(a_i+1)$. Summing cubes gives $f_i=(1+3a_i^2)/4=1+x_i$.

Now $\prod_i(1+x_i)\ge(1+\sum_i x_i/2)^2$ is equivalent to
$$
 (x_1-x_2-x_3-2x_2x_3)^2\le4x_2x_3(1+x_2)(1+x_3).
$$
Taking $u_i=\operatorname{arsinh}\sqrt{x_i}$ gives exactly $|u_2-u_3|\le u_1\le u_2+u_3$ by the addition formulas. The map from $s=a_i-1$ to $u_i$ is strictly increasing and strictly concave on $s>0$, continuous at zero with value zero. Indeed writing $v=1+s$, its derivative is
$$
 \frac{\sqrt{3}\,v}{\sqrt{v^2-1}\sqrt{1+3v^2}},
$$
a product of strictly decreasing positive factors up to a constant. Hence the map is strictly subadditive for positive arguments, giving strict triangles unless some $a_i=1$. In that case a pure one-mode marginal factors off and the other two parties share a pure pair, giving equality.

## An arbitrary number of modes with a zero cross block

Take $X=I+Y$ as in [replica.md](replica.md), for a covariance or a real precision. Suppose $Y_{BC}=0$ and write $U=Y_{AB}Y_{BA}$, $V'=Y_{AC}Y_{CA}$. Then $U,V'\ge0$ and $U+V'<I$ by Schur complementation. For $l(s,t)=\log\det(I-sU-tV')$ and $b=1/4$, the same complementation gives
$$
 -\log Q=l(b,1)+l(1,b)-l(1,1)-l(b,b).
$$
For example, the cut at A and the distinct-phase determinant have identical numerators after scaling, since both halve the off-diagonal blocks in magnitude. With $M=I-sU-tV'$ the last display equals
$$
 \int_b^1\!\!\int_b^1\|(V')^{1/2} M^{-1} U^{1/2}\|_F^2\,ds\,dt.
$$
This follows by taking the negative mixed derivative of $l$. Vanishing implies the integrand vanishes everywhere on the rectangle. The matrix inside the norm has rational entries in $s,t$ with constant real coefficients, hence it vanishes also at $(0,0)$. This gives $V'U=0$, equivalent to orthogonality of the two incident ranges, or $Y_{BA}Y_{AC}=0$. By [the splitting lemma](split.md) this is the Gaussian triangle case; conversely it makes the integral zero. The missing block need only vanish for the matrix being tested.
