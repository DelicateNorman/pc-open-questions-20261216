# Uniform two-constraint density estimate

This lemma supports the [restricted-gap proof](cylinders.md). The exponential case is also used in [Arezzo and Scardicchio, Lemma III.6](https://arxiv.org/pdf/2611.02025v1). Here we need a relative estimate uniform up to collapse of the residual variance. Standardizing the one-site variable **before** taking the two-dimensional local limit avoids a singular covariance.

## 1. The family of tilts

For each $\beta\ge0$ choose $\eta$ so the density
$$
 \rho(y)=Z^{-1}\exp(-\eta y-\beta y^2),\qquad y\ge0
$$
has mean one. For $\beta=0$ use $\eta=1$; otherwise the mean decreases strictly from infinity to zero with increasing $\eta$ (differentiate to get minus the variance, and complete the square or rescale at the endpoints). Write $e=E Y^2$, $u=e-1$, $\Sigma$ for the covariance matrix of the vector $(Y,Y^2)^T$, and $S=\log Z+\eta+\beta e$. Integration of $(y\rho)'$ gives $\eta+2\beta e=1$. Differentiation along the mean constraint gives
$$
 \frac{de}{d\beta}=-\det\Sigma/u<0,\qquad \frac{d S}{de}=\beta .
$$
The covariance is positive definite since no nonzero linear combination of $Y,Y^2$ is constant. The parameters vary smoothly at every finite positive $\beta$ by implicit differentiation. As $\beta\downarrow0$ the root is trapped between $1-\delta$ and $1+\delta$ for every $0<\delta<1$, by convergence of the means there. Moments and their right derivatives at zero follow by exponential domination.

For $\beta\to\infty$ this is a normal distribution with center $h=-\eta/(2\beta)=e-1/(2\beta)$ and variance parameter $1/(2\beta)$ conditioned to be nonnegative. Since $h\ge1-1/(2\beta)$, the standardized cutoff goes to minus infinity. The normal mean shift is $o(\beta^{-1/2})$, hence $h\to1$ and $2\beta u\to1$. Thus $e$ parametrizes exactly $(1,2]$, and $\beta u$ has positive infimum on $0<u\le1-\delta$.

Set $T=(Y-1)/\sqrt u$, $B=(T,T^2-1)^T$ and let $\Gamma=E[BB^T]$. The laws of $T$ including the limiting standard normal have densities continuous as a family in $L^1$, uniformly bounded, with moments of every fixed order uniformly bounded and continuous. Indeed this follows by dominated convergence from the preceding truncated normal representation at infinity and exponential or Gaussian domination on finite parameter intervals (translations of the cutoff affect at most one point in pointwise convergence). The covariance matrices $\Gamma$ therefore have eigenvalues uniformly bounded above and away from zero by compactness and positivity also at the two endpoints.

The centered vector $(Y-1,Y^2-e)^T$ equals $LB$ with
$$
 L=\begin{pmatrix}\sqrt u&0\\2\sqrt u&u\end{pmatrix},
 \qquad \Sigma=L\Gamma L^T,\qquad \det\Sigma=u^3\det\Gamma.
$$
To bound the derivative of the determinant, write $b_2=(0,1)^T$. The density score $\partial_e\log\rho$ is a linear combination of the two centered statistics with coefficient vector $\Sigma^{-1}b_2$: differentiate their uncentered expectations $(1,e)^T$. Thus the score equals $B^T\Gamma^{-1}b_2/u$. In differentiating $\Sigma$ the terms from differentiating the centers have zero expectation. Consequently
$$
 \partial_e\log\det\Sigma
 ={\rm tr}\left(\Gamma^{-1}E[BB^T\,\partial_e\log\rho]\right)=O(1/u).
$$
Here we change coordinates **after** differentiating the original covariance; $L$ is not treated as a constant in a derivative of $L\Gamma L^T$.

## 2. A uniform local limit

Let $\phi(\xi)=E\exp(i\xi^TB)$. The sum of three independent copies of $B$ has a bounded density, uniformly over the family. To see this, bound the three scalar densities by their common supremum and rotate the three real variables orthogonally so that the first coordinate is their sum divided by $\sqrt3$. At fixed sum $s$ the second statistic equals $s^2/3-3$ plus squared radius in the other two coordinates. Polar integration gives the bound $\pi/\sqrt3$ times the cubed supremum. Hence by Plancherel
$$
 \sup_{\beta}\int_{\mathbb R^2}|\phi(\xi)|^6\,d\xi<\infty .
$$
For any $h>0$, $\sup_{\beta,|\xi|\ge h}|\phi(\xi)|<1$. On compact annuli use continuity and the fact that a nonconstant real polynomial of degree at most two cannot be constant modulo $2\pi$ on an interval. At infinity apply Riemann–Lebesgue to $\phi^3$ uniformly: the family of three-copy densities is compact in $L^1$ since products vary continuously in total variation and taking their image by a fixed map cannot increase this distance. A finite net then suffices.

Near zero, $\phi(\xi)=1-\xi^T\Gamma\xi/2+O(|\xi|^3)$ uniformly. For small fixed $h$ this gives $|\phi(\xi)|\le\exp(-c_0|\xi|^2)$ on $|\xi|\le h$ with $c_0>0$. Thus $\phi(\xi/\sqrt n)^n$ differs from $\exp(-\xi^T\Gamma\xi/2)$ by $o(1)$ in $L^1$ uniformly. Indeed use uniform expansion on bounded sets, Gaussian domination up to $h\sqrt n$, and the sixth-power integral times $n$ and an exponentially decaying factor outside. Fourier inversion yields a uniform absolute $o(1)$ density error for the normalized sum $n^{-1/2}\sum B_j$ compared with the corresponding centered normal. At zero the normal density $1/(2\pi\sqrt{\det\Gamma})$ stays bounded away from zero, so this error is relative there.

## 3. Returning to the original constraints

The density of the sum of $n$ independent $(Y,Y^2)$ at $(n,ne)$ is therefore
$$
 \frac{1+o(1)}{2\pi n\sqrt{\det\Sigma}}
 =\exp(-nS(e))\,\Omega_n(n,ne).
$$
The factor $n\det L$ comes from the linear change of coordinates. The exact equality on the right uses the constant value of the product density at the constraints. These density identities may be evaluated at interior points: the coarea integral on a sphere in a sum hyperplane varies continuously there by translation and scaling, since coordinate-zero sections have angular measure zero. Equivalently use continuous versions from Fourier inversion. Rescaling each $Y$ by $c>0$ gives
$$
 \Omega_n(nc,nc^2e)
 = c^{n-3}\Omega_n(n,ne)
 = \frac{(1+o(1))\exp(n[\log c+S(e)])}{2\pi n c^3\sqrt{\det\Sigma}} .
$$
The errors are uniform over $1<e\le 2$.

Finally, at $\beta=0$ this argument gives $\sup_{s,t}e^{-s}\Omega_n(s,t)=O(n^{-1})$ for the continuous density, with $n e^{-s}\Omega_n(s,t)\to1/(4\pi)$ whenever $(s-n,t-2n)=o(\sqrt n)$. Indeed the exponential has covariance matrix for its first two powers with rows $(1,4),(4,20)$ and determinant four.
