# Bounds for the full class

Notation and references are those of the [statement](statement.md). The outer estimate below is classical; the explicit deeper trees and comparison with Fig. 5 are calculations for review.

## A spectral outer bound

Write $\delta=a-b$, $A=b+f\delta$ and let $P$ be the orthogonal projection onto mean-zero periodic gradients in complex vector $L^2$. Use the inner product linear in its second entry. Multiplication by $\chi$ acts on every component. On this gradient space $T=P\chi P$ is self-adjoint with $0\le T\le I$. The cell equation implies
$$
(bI+\delta T)\nabla u_j=-\delta g_j,\qquad g_j=P(\chi e_j).
$$
The imaginary part of $b+s\delta$ is at least one for $0\le s\le1$. Hence the inverse exists and the diagonal responses are
$$
z_j=A-\delta^2\langle g_j,(bI+\delta T)^{-1}g_j\rangle.
$$
Indeed the mean of the gradient is zero and $\chi$ is real. By the spectral theorem the last inner product is an integral of $1/(b+s\delta)$ against a positive measure of mass $\|g_j\|^2$. On each nonzero Fourier mode the symbol of $P$ is a rank-one orthogonal projection, so
$$
\sum_{j=1}^3\|g_j\|^2=\sum_{k\ne0}|\widehat\chi(k)|^2=f(1-f).
$$
The measure averaged over $j=2,3$ thus has mass at most $f(1-f)/2=3/25$. It follows that $(z_2+z_3)/2$ is a convex average of $A$ and points
$$
Z(s)=A-\frac{3\delta^2}{25(b+s\delta)},\qquad 0\le s\le1 .
$$
Use the measure divided by $3/25$ on this curve, with the remaining weight on $A$. This argument requires no symmetry of the approximating cells.

In coordinates $w(z)=(z-(M+C)/2)/(i(C-M))$,
$$
w(A)=(-80+37i)/102,\qquad
w(Z(s))=\frac{(-210+40i)s+99-36i}{(240+60i)s-120-90i}.
$$
Squaring gives $|w(Z(s))+19/60|^2=1261/3600$, with $Z(3/10)=M$ and $Z(3/5)=C$. Thus the rightmost coordinate is bounded by $(\sqrt{1261}-19)/60$. Passing to a uniaxial limit gives the asserted upper estimate. A point admitted by these spectral constraints need not be realizable.

## Realizability of the laminates

For a layer normal to axis $j$ the tangential electric field and normal flux are constant across layers. Thus for diagonal child tensors one takes the weighted harmonic mean on $j$ and arithmetic means elsewhere. All imaginary parts stay positive: reciprocation maps the upper half-plane into the lower half-plane and conversely. The final equal mixture normal to axis 1 with a quarter-turn copy about that axis takes $(X,Y,Z)$ to $(X,(Y+Z)/2,(Y+Z)/2)$, as in [1, Eq. (2)].

Here is a cell justification of the separated-scale limit used in [1,3]. It suffices to use rational layer widths. First fix two periodic child cells; their tensors need not be diagonal. For each prescribed mean field, solve for piecewise constant macroscopic fields in the two slabs with the same tangential field and the same normal flux. The normal equations are scalar, with coefficients the normal diagonal entries of the child tensors. These have imaginary part at least one by testing the cell equation against the corrector and using the mean field. Their weighted reciprocal sum is nonzero. This slab solution depends continuously on the tensors.

Tile each slab with copies of its child of period $1/N$ for $N$ divisible by the width denominators. This preserves the exact phase amounts. In each child at its macroscopic field, the electric fluctuation is a periodic gradient and the flux fluctuation is divergence free and mean zero. The latter is the curl of a periodic $H^1$ vector potential by Fourier series. Add these fluctuations to the macroscopic fields using the gradient and curl of the respective potentials evaluated at $Nx$, divided by $N$ and cut off at slab interfaces **before** differentiation. Take the cutoff to be one except within a fixed number of cell layers of the interfaces, zero at the interfaces, with derivative $O(N)$.

The resulting trial field is compatible with the imposed mean, and the trial flux is divergence free with the slab mean: the macroscopic pieces have matching tangential field and normal flux. Their constitutive residual $J_{\rm trial}-\epsilon E_{\rm trial}$ vanishes off the cutoff strips and has $L^2$ norm $O(N^{-1/2})$ there by cell scaling (for the fixed children). Testing the difference equation with the potential difference and taking the imaginary part bounds the $L^2$ error of the field by this residual norm, since $\operatorname{Im}\epsilon\ge1$. The mean flux error tends to zero as well. Now take a diagonal sequence as the child tensors approach their limits. Iteration proves inclusion in the stated closure; the quarter-turn preserves the cubic lattice. This also explains why physical symmetry need only hold in the limit.

## Explicit inner bounds

All entries below are **amounts**, not conditional fractions. Normalize by the total and at each join use child weights proportional to their total amounts. Take the integer lists $p,q$ in [verify.py](verify.py). The initial pair $(p_0,q_0)$ of phases $(a,b)$ is layered normal to 3. For $j=1,\ldots,k$:

1. Layer a fresh pair $(p_j,q_{2j-1})$ normal to 2.
2. Join the current tree with that pair normal to 1.
3. Add $q_{2j}$ of pure $b$ normal to 3.

Finish with the equal quarter-turn mixture normal to 1. The depth is at most $2k+2$. The sum of the $p$ entries is exactly two fifths of the total. With $p=(23,7,10)$, $q=(11,6,6,9,28)$ the result has $0.252331056<H<0.252331057$, already above both [Fig. 5 bounds](trees.md). The last example in the script has $k=12$ and $0.253010996<H<0.253010997$. Both intervals refer to **individual examples**, not to the supremum.

For a direct check let $U,V$ denote the current mass $m$ times the respective transverse entries before symmetrization. Initially $m=p_0+q_0$, $U=p_0a+q_0b$, $V=m^2/(p_0/a+q_0/b)$. At one step with fresh amounts $l,r$ and coat $t$, put $m'=m+l+r$. Update simultaneously:
$$
U\gets U+(l+r)^2/(l/a+r/b)+tb,\qquad
V\gets\frac{(m'+t)^2}{(m')^2/(V+la+rb)+t/b},\qquad
m\gets m'+t .
$$
Then $z=(U+V)/(2m)$. [controls.py](controls.py) compares this recursion with full three-component tensors in exact arithmetic.
