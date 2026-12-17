# From a common trace to coercive transmission problems

This note uses the [statement](statement.md) and its references. The transmission idea is from Finch–Hickmann [3]; compare also the expansions in [1,4,5]. We use **real positive Laplace parameters** for the comparison estimate. In this note $n=c^{-2}$, $B$ is the unit ball, and $f$ may change sign.

## Meromorphic family

For $\operatorname{Re} z>0$ put
$$
 U(z)=z^{-1}\int_0^\infty e^{-zt}u(t)\,dt,\qquad
 (-\Delta+z^2 n)U(z)=nf .
$$
Energy conservation and at most linear growth of the $L^2$ norm justify this. Let $G_z$ have convolution kernel $e^{-z|x|}/(4\pi|x|)$. On $B$ the continuation equation is
$$
 (I+z^2 G_z(n-1))U(z)=G_z(nf),
$$
where both inputs to $G_z$ are supported in $B$. This follows first for real $z>0$ by whole-space inversion and uniqueness. On $L^2(B)$ the integral operators are entire Hilbert–Schmidt families by local square integrability of the kernel and its Taylor series on bounded sets. The operator on the left is the identity at zero. Analytic Fredholm theory gives a single-valued meromorphic $U$ on the whole plane, analytic near zero. The formula $G_z(nf-z^2(n-1)U)$ continues it to every bounded spatial set. Interior elliptic estimates on larger sets give the same continuation in local Sobolev norms of arbitrary order; all sources and coefficients are smooth.

For two models with the same observation, $U_1,U_2$ coincide outside $B$ for real $z>0$ by the decaying exterior Dirichlet problem. By continuation they agree there meromorphically. Thus
$$
 W_j(z)=U_j(z)-U_j(-z),\qquad (-\Delta+z^2 n_j)W_j=0
$$
agree outside $B$ and have identical Cauchy data on its boundary wherever both are regular. This subtraction uses the continued family, not an exponentially growing time integral.

## Why a nonzero source suffices

If $W$ were identically zero, for small real $\tau>0$ the exterior solutions $U(i\tau)=U(-i\tau)$ would be both incoming and outgoing, by their displayed volume potentials. Hence they vanish outside the ball: in each spherical harmonic the two radial Hankel functions are linearly independent by their nonzero Wronskian. The meromorphic identity theorem now gives $U(z)=0$ outside $B$ for all positive $z$.

Here is the known-speed injectivity argument needed at this point. On $B$, $U(z)$ then equals $(A+z^2)^{-1}f$ for the positive Dirichlet realization $A=-n^{-1}\Delta$ in $L^2(B,n\,dx)$. Its normal derivative vanishes as well. The resolvent has compact spectral decomposition; at each distinct eigenvalue $\lambda$ of $A$, the residue at the spectral parameter $-z^2=\lambda$ gives the spectral projection of $f$ up to sign. This expansion holds in the operator domain locally at the pole after removing its principal part, so the normal trace may be taken. Consequently each projected function has zero Dirichlet and Neumann data. Extend by zero across the sphere and use elliptic unique continuation for $-\Delta-\lambda n$ to obtain zero. Completeness gives $f=0$. Applying this argument to a source difference also proves recovery of $f$ once $c$ is known.

It follows that for nonzero $f$ there are arbitrarily large positive $z$ away from the poles of both branches for which $W\ne0$: a nontrivial scalar pairing has only isolated zeros and poles. A nonzero such $W$ cannot vanish on any open set by elliptic unique continuation. In particular a common trace from nonzero sources requires nontrivial matched solutions of the two **homogeneous** equations for arbitrarily large positive $z$. No hypothesis that $\int nf\ne0$ is required. The argument works without a decay assumption at large time beyond the energy estimate above.
