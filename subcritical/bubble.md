# A sharp test on deformed dipoles

This is a transfer theorem. We give the exact input hypotheses to separate the local construction from the choice of outer extension. Throughout this note assume the [scaling bound on H](tensor.md). Take a saturated pair $u_j,u$ as in [the concentration theorem](concentration.md). Assume:

* The entire singular derivative of $w=u^{-1}$ is a jump of length one across the sphere $\Gamma=\partial B(e_3/2,1/2)$ compactly contained in $Y$. Thus $D=\mathcal H^2(\Gamma)=\pi$.
* Two source half-balls have the following pole profiles, for $\xi\in S^2$ with $\xi_3>0$ and $0<r<1$:
$$
 u(r(\xi_1,\xi_2,-\xi_3))=(1-r)\xi_3\xi,\qquad
 u(e_3+r\xi)=(1+r)\xi_3\xi.
$$

These are the local profiles in [1, Appendix A, regions a and e]. See [inputs.md](inputs.md) for the spherical recovery input and boundary conventions.

**Theorem.** For every smooth orientation-preserving bi-Lipschitz target diffeomorphism $\Phi$ as in the tensor note, put $f=\Phi\circ u$. For $1<p<2$, $\Phi\circ u_j$ already recovers $E_p(f)$. At exponent two the infimum of the liminf of $E_2$ along orientation-preserving bi-Lipschitz homeomorphisms onto $\Phi(Y)$ with the corresponding fixed boundary data converging weakly in $H^1$ to $f$ is
$$
 E_2(f)+2\mathcal H^2(\Phi(\Gamma)).
$$
This comparison is at a specified target map, not an assertion about the minimizing map for its boundary data.

## Lower bound and the issue with the direct sequence

The inverse of $f$ is $w\circ\Phi^{-1}$ and its singular variation is area on $\Phi(\Gamma)$. Indeed changing variables in the distributional derivative pushes $Dw\,\operatorname{adj}D\Phi$ forward by $\Phi$ (the Piola identity, or integration by parts after smooth local approximation). On the jump part the normal row transforms to $n^T\operatorname{adj}D\Phi$, of norm equal to the surface Jacobian. There is no other singular term. Apply the concentration theorem to any sequence along a finite liminf, giving the lower bound.

By (2) and the composition result in [the tensor note](tensor.md), the direct sequence has critical defect $\int_\Gamma |D_\tau\Phi|^2\,dS$, the sum of the squared images of two orthonormal tangent directions integrated over the sphere. This equals twice the image area only when the restriction is conformal: the pointwise difference is the square of the difference of the two tangential singular values.

## Near-conformal parameter choices

There are smooth orientation-preserving diffeomorphisms $k_m$ of $\Gamma$, identical near the point $0\in\Gamma$, such that
$$
 \int_\Gamma |D_\tau(\Phi\circ k_m)|^2\,dS\to 2\mathcal H^2(\Phi(\Gamma)).
$$
Indeed by smooth uniformization of the two-sphere applied to its pullback metric under $\Phi$, choose a diffeomorphism $k$ making $\Phi\circ k$ conformal on the sphere. Use a reflection if necessary for orientation and precompose with a round rotation to ensure $k(0)=0$. Here we invoke the classical uniformization theorem; see e.g. H. P. de Saint-Gervais, [Uniformization of Riemann Surfaces](https://doi.org/10.4171/145).

In a common source and target chart centered at that point write $k(x)=Bx+R(x)$ with $B\in GL^+(2)$, $R=O(|x|^2)$ and $DR=O(|x|)$. Choose a smooth path $B_s$ from $I$ to $B$ in $GL^+(2)$. In a disk of radius $\rho$ replace $k$ by
$$
 B_{\theta(|x|)} x +\theta(|x|)R(x)
$$
where $\theta$ equals zero near the center, one near the outer circle, and $|r\theta'(r)|$ is as small as desired using a long fixed transition on the log radius.

The derivative differs from $B_\theta$ by at most $C(\rho+\sup|r\theta'|)$. Thus the replacement is a local diffeomorphism with uniformly bounded derivatives for small $\rho$, hence a global diffeomorphism (a connected covering of a simply connected sphere). Shrinking the disk proves the claim by boundedness of the integrands there.

## Extension in a thin collar

Fix one such $k_m$, now denoted by $h$. In stereographic coordinates from the point $0\in\Gamma$ this is a compactly supported change $K$ of the plane. Join it to the identity by
$$
 K_s(z)=s K(z/s)\quad(0<s\le1),\qquad K_0(z)=z .
$$
These maps and their inverses are uniformly Lipschitz in space and parameter (for the inverse use $K^{-1}$; the parameter derivative $K(z/s)-DK(z/s)(z/s)$ vanishes outside the rescaled support and is bounded inside). Returning to the sphere gives $h_s$, all equal to identity on a fixed neighborhood of $0$. Derivative bounds here may depend on $m$.

Use signed normal coordinates $y=\gamma+t n(\gamma)$ in a collar $|t|<\delta$ of $\Gamma$. For a smooth bump $\chi$ supported on $[-1,1]$, positive inside, at most one and equal to one near zero, define
$$
 \Psi_\delta(\gamma,t)=(h_{\chi(t/\delta)}(\gamma),t)
$$
in these coordinates, and identity outside. For small $\delta$ this is a bi-Lipschitz self-homeomorphism of $Y$ equal to identity near its boundary. Its Jacobian is bounded above and away from zero independently of $\delta$: the coordinate derivative is block triangular with tangential block uniformly bi-Lipschitz and normal entry one, and the collar volume factors are bounded in both directions. The only possible nonsmooth points are the two collar endpoints over the stereographic chart origin where the support shrinks to a point. They are off $\Gamma$. Thus the tensor note applies to each fixed $\Phi\circ\Psi_\delta$, with defect
$\int_\Gamma |D_\tau(\Phi\circ h)|^2\,dS$.

## The normal shear is cheap only after pullback

On the moved collar, away from a fixed neighborhood of $0$, write $y=l\xi$ with $|\xi|=1$. Here $\xi_3$ is bounded below by a positive constant and $l/\xi_3$ is near one, since the sphere on this ray is $l=\xi_3$. Up to a null set the two pole formulas exhaust the preimage by a.e. injectivity and positive Jacobian. There
$$
 t(u(x))(1+t(u(x)))=|u(x)|^2-u_3(x)=(1\pm r)(\pm r)\xi_3^2 .
$$
Consequently $r\le C_m\delta$ (use $1\pm r=l/\xi_3$) and $|\nabla(t\circ u)|\le C_m$: angular derivatives on the right are $O_m(r)$, canceling the polar factor $1/r$. Thus on the affected source set of volume $O_m(\delta^3)$,
$$
 |D(\Phi\circ\Psi_\delta\circ u)|\le C_m(|Du|+\delta^{-1}).
$$
The extra squared integral there tends to zero. The volumetric density is bounded by $C_m(1+H(J_u))$ using the determinant bounds, so its integral there also tends to zero. Outside, the maps agree with $f$. This proves strong $H^1$ and energy convergence of the modified targets to $f$ for each fixed $m$.

Choose $m\to\infty$, next a sufficiently small $\delta_m$ for each $m$, then a sufficiently late term of the composed sequence for those fixed parameters. Choose the errors in energy and $L^2$ distance to the corresponding target below $1/m$ at each step. Bounded energies and $L^2$ convergence give weak $H^1$ convergence to $f$. The boundary values were never changed by the collar. This proves the upper bound.
