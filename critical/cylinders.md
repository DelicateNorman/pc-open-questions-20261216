# A sharp restricted gap at the critical energy

We use the geometry and variational convention of Arezzo and Scardicchio [1, §§III–IV](https://arxiv.org/pdf/2611.02025v1). The [question](statement.md) is about the unrestricted gap. Here is a partial result for review.

**Theorem.** Let $1\le d=d_N=o(\sqrt N)$. In the variational problem for $\lambda_N$ restrict $f$ to functions of the first $d$ coordinates. The resulting infimum tends to $1/4$. The same holds for any prescribed subset of this size, by exchangeability.

In particular $\limsup\lambda_N\le 1/4$. The restricted lower bound permits arbitrary dependence on $N$, even functions supported in rare parts of the marginal. It does not apply if the indices are selected from the sample, e.g. by taking the largest coordinate. Nor does it cover sums of local functions involving all sites.

## 1. Geometry

Write $x=(q_1,\ldots,q_d)$, $r=|x|$, $b=\sum x_i$, $n=N-d$ and
$$
 c=(N-b)/n,\qquad D=2N-r^2-nc^2,\qquad e=(2N-r^2)/(nc^2),\qquad u=e-1=D/(nc^2).
$$
The residual $n$ coordinates have mean $c$ and squared distance $D$ from the constant vector $c\mathbf 1$. Uniformly $c=1+o(1)$ since $b\le\sqrt d\,r\le\sqrt{2Nd}$. In the positive orthant the projected open domain is $D>0$ up to a null set. Indeed the required residual squared norm is strictly between $nc^2$ and $(nc)^2$ there for large $N$; moving from the constant vector toward a vertex realizes it. The set with $D=0$ has zero surface measure, as do the coordinate faces.

Let $p$ be the marginal density. By the constant coarea factor of the constraints on the original surface (see [1, (10)–(13)]), it is proportional to
$$
 \Omega_n(nc,2N-r^2),\qquad
 \Omega_m(s,t)=\int_{[0,\infty)^m}
 \delta\left(s-\sum y_j\right)\delta\left(t-\sum y_j^2\right)dy .
$$
The normalizing divisor is $\Omega_N(N,2N)$. These expressions denote coarea densities.

For $f=g(x)$ the intrinsic energy is
$$
 {\cal E}(g)=\int \nabla g^T G\nabla g\,p\,dx,\qquad
 G=I-\frac{\mathbf1\mathbf1^T+(x-\mathbf1)(x-\mathbf1)^T}{N}.
$$
Indeed the two full normal vectors $\mathbf1,q-\mathbf1$ are orthogonal with squared length $N$. Taking the complementary two-by-two Gram determinant gives
$$
 \det G=\frac{n[D+n(c-1)^2]-n^2(c-1)^2}{N^2}
       =\frac{n^2c^2u}{N^2}.
$$
Here the off-diagonal entry before squaring is $n(c-1)$ up to sign. Thus $I\ge G\ge (\det G)I>0$. This calculation works also for an $H^1$ function factoring through $x$: the projection is a submersion where $D>0$, so smooth local product charts and slicing give $g\in H^1_{\rm loc}$ there and the weak chain rule gives the formula. No regularity at the exceptional corners of the original surface is needed.

## 2. Two density estimates

Choose $R=R_N$ with
$$
 d\ll R^2\ll\sqrt N
$$
where both ratios tend to zero. In particular $R\to\infty$.

**Bulk.** On $r\le 2R$ the orthant lies within $D>0$, $G=I+o(1)$ in operator norm and
$$
 p(x)=(1+o(1))\exp(-b)
$$
uniformly. Indeed $e^{-s}\Omega_m(s,t)$ is the joint density of the sum and sum of squares of $m$ independent mean-one exponentials. The numerator is evaluated at deviations $d-b,2d-r^2=o(\sqrt n)$ and the denominator at its center. The local limit estimate in [tilt.md](tilt.md) gives the ratio, including $N/n\to1$. The matrix error is bounded by $(d+|x-\mathbf1|^2)/N$.

**Tail.** For $r\ge R$ in the domain one has $0<u\le1$, since
$$
 2nc^2-(2N-r^2)=r^2+2d-4b+2(d-b)^2/n>0
$$
by $b\le \sqrt d\,r$. For $1<e\le2$ let $Y$ on the positive half-line have density proportional to $\exp(-\eta y-\beta y^2)$ with mean one and second moment $e$. Define $S(e)$ as its differential entropy and $\Sigma(e)$ as the covariance of $(Y,Y^2)$. The [tilt lemma](tilt.md) gives a positive comparison density
$$
 w(x)=\frac{\exp(n[\log c+S(e)])}
 {2\pi n\,\Omega_N(N,2N)c^3\sqrt{\det\Sigma(e)}} ,
 \qquad p(x)=(1+o(1))w(x)
$$
uniformly even as $u\downarrow0$. We use
$$
 S'(e)=\beta,\qquad \eta=1-2\beta e,\qquad
 u\left|\frac{d}{de}\log\det\Sigma\right|\le C.
$$
Also $\beta\ge0$ and $\beta u$ is bounded away from zero for $0<u\le1-\delta$ for each fixed $0<\delta<1$. These facts are proved in the lemma. We differentiate only $w$, never the relative error.

## 3. No escape to the edge

Use $A_i=x_i^2/r^2$ and the field $V=uA$ in the tail. It has
$$
 V^TG^{-1}V\le \left(\frac{N}{nc}\right)^2 u\le1+o(1),
 \qquad -\frac{{\rm div}(wV)}{w}\ge 1-o(1).
$$
For the first claim use $\sum A_i=1$, $A_i\ge0$ and §1. To prove the second, put $m=A\cdot x=\sum x_i^3/r^2$. Then $r\ge m\ge r/\sqrt d\to\infty$ uniformly by the power-mean inequality. Since
$$
 \partial_i u=\frac2n\left(\frac e c-\frac{x_i}{c^2}\right),
 \quad {\rm div}\,A=\frac{2(b-m)}{r^2},
$$
the divergence of $V$ is $O(\sqrt d/r+(1+r)/n)=o(1)$. The logarithmic derivative of the prefactor $c^{-3}(\det\Sigma)^{-1/2}$ along $V$ is $O((1+r)/n)=o(1)$ by §2. The remaining contribution to the negative weighted divergence is
$$
 -V\cdot\nabla n[\log c+S(e)]
 =\frac u c+2\beta u\left(\frac{m}{c^2}-\frac e c\right).
$$
The parenthesis tends uniformly to positive infinity. For $u\le 1-\delta$ the second term alone diverges. For $u>1-\delta$ the sum is at least $(1-\delta)/c$. Sending $\delta$ to zero proves the claim.

For a real function $h$ of finite projected energy and second moment vanishing on $r\le R$ (we will use a cutoff), integration by parts and Cauchy–Schwarz now give
$$
 (1-o(1))\int h^2 w\le 2\int h\nabla h\cdot V\,w
 \le (2+o(1))\left(\int h^2 w \int \nabla h^T G\nabla h\, w\right)^{1/2}.
$$
All integrals here are over the tail. Replacing the density by $p$ after this calculation gives
$$
 \int h^2p\le (4+o(1)){\cal E}(h).
$$

For clarity, at each fixed sufficiently large $N$ one may insert smooth cutoffs zero for $u\le s$ or some $x_i\le s$, one when all these quantities exceed $2s$, with one-variable derivatives bounded by $C/s$. The field has $V_i=O_N(x_i^2)$ and $V\cdot\nabla u=O_N(u)$, so cutoff errors tend to zero by integrability of $h^2w$ as $s\downarrow0$. The displayed lower bound on the negative weighted divergence permits passage by Fatou, and the cross term is absolutely integrable. At $r=R$ use the zero extension of $h$ to smaller radii; the tail formulas extend slightly inside $R$. This argument does not impose a Dirichlet boundary condition on the physical faces.

## 4. Patching and sharpness

Let $\nu$ be product mean-one exponential measure on the orthant. It satisfies
$$
 {\rm Var}_\nu g\le4\int|\nabla g|^2\,d\nu .
$$
Indeed in one dimension subtract the value at zero, integrate the square against $-d(e^{-x})$ on finite intervals, drop the nonpositive endpoint term and apply Cauchy–Schwarz. Tensorization follows by successive conditional variances and Jensen's inequality.

Take Lipschitz $\chi=\cos\theta,\ \psi=\sin\theta$ with $\theta$ zero up to $R$, linear in $r$ from zero to $\pi/2$ between $R$ and $2R$, and constant afterwards. For $g$ centered and normalized to variance one under $p$, extend $\chi g$ by zero in the rest of the orthant. By the bulk comparison it belongs to the product form domain and
$$
 \left|\int\chi g\,d\nu\right|
 \le o(1)+\left(\int_{r>R}p\right)^{1/2}
 \le o(1)+\sqrt{2d}/R=o(1),
$$
using relative comparison, $\int gp=0$ and the exact identity $\int r^2p=2d$ by symmetry.

Thus the product inequality and §§2–3 give
$$
 \begin{aligned}
 1 &= \int (\chi g)^2 p+\int(\psi g)^2p\\
 &\le (4+o(1))({\cal E}(\chi g)+{\cal E}(\psi g))+o(1)\\
 &\le (4+o(1))\big({\cal E}(g)+\pi^2/(4R^2)\big)+o(1).
 \end{aligned}
$$
Indeed the mixed terms cancel by $\chi^2+\psi^2=1$, and $G\le I$. All errors are uniform in the normalized $g$.

For the other direction fix $0<s<1/2$. The one-site trial $g(x)=e^{s x_1}$ has limiting quotient
$$
 \frac{s^2/(1-2s)}{1/(1-2s)-1/(1-s)^2}=(1-s)^2.
$$
To justify this use the **one-coordinate** marginal: it converges pointwise to $e^{-x_1}$ and is bounded by $C e^{-x_1}$ by the global density bound for exponential sums in [tilt.md](tilt.md). Also $0\le G_{11}\le1$ and $G_{11}\to1$ at each fixed $x_1$. Dominated convergence applies. Taking $s\uparrow1/2$ only after this limit proves sharpness. At $s=1/2$ the limiting second moment is infinite.

The [finite checks](README.md) concern identities used here. The proof does not exchange the infimum over all functions on $M_N$ with an infinite-volume limit.
