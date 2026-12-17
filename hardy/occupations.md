# The ball optimizes the homogeneous occupation functional

This comparison concerns the **momentum occupation functional only**, not arbitrary inhomogeneous Slater determinants. Use $b=3+a$ and $0<a<2$. With $d\nu(p)=dp/(2\pi)^3$, define
$$
 K(n)=\int |p|^b n(p)d\nu(p),\qquad
 J(n)=\iint |p-q|^a n(p)n(q)d\nu(p)d\nu(q).
$$
For measurable $0\le n\le1$ of finite positive mass and finite $K$, the quotient $2K(n)/(C_a J(n))$ is minimized exactly by indicators of balls centered at zero, up to null sets. Here
$$
 C_a=\int_{\mathbb R^3}\frac{1-\cos z_1}{|z|^{3+a}}dz
 =\frac{2\pi^2}{(1+a)\Gamma(1+a)\sin(\pi a/2)}.
$$
The value follows by angular averaging and the cosine integral in [gas.md](gas.md). The quotient is the kinetic density divided by the interaction density built from the homogeneous two-point expression $\rho^2-|\int e^{ipz} n(p)d\nu(p)|^2$, where $\rho=\int n\,d\nu$. Indeed expand the square, then integrate $1-\cos((p-q)\cdot z)$ with the interaction kernel. In particular the minimum is $F(a)$ in [gas.md](gas.md).

## Proof

Dilation preserves the quotient as both functionals scale by the power $6+a$. Match the mass to that of the unit ball $B$, then use the measure $dm=dp/|B|$ in both integrals in place of $\nu$ (this changes the quotient by a fixed factor). Let $n_0=1_B$, $T=3/(6+a)$ and
$$
 U(p)=\int_B |p-q|^a\,dm(q),\qquad E=\int_B U(p)\,dm(p).
$$
For $\delta=n-n_0$ of zero mass the quadratic term with kernel $|p-q|^a$ is nonpositive. Indeed the integral formula for $C_a$ expresses it as
$$
 -C_a^{-1}\int |z|^{-3-a}\left|\int e^{ip\cdot z}\delta(p)\,dm(p)\right|^2 dz.
$$
Fubini before cancellation follows from the finite $a$th moment of $|\delta|$. Consequently to prove $K(n)/J(n)\ge K(n_0)/J(n_0)$, it suffices to show
$$
 \int W(p)\delta(p)\,dm(p)\ge0,\qquad
 W(p)=|p|^b-\frac{2T}{E}U(p).
$$

Writing $r=|p|$, one has $U(1)=(6+a)E/6$: differentiate the integral of $|p-q|^a$ over two concentric balls of common radius $R$ at $R=1$. Scaling gives $(6+a)E$ and the two boundary terms give $6U(1)$. Hence $W(1)=0$.

In addition, $U$ is concave as a function of $r^2$. Its distributional Laplacian is
$$
 \Delta U(p)=a(a+1)\int_B |p-q|^{a-2}dm(q),
$$
which is continuous, radial and nonincreasing in radius. There is no delta term since the flux at zero vanishes; the second derivatives of the kernel are locally integrable. Monotonicity follows by layer cake since the intersection volume of two balls is nonincreasing in their separation (slice parallel to the line of centers). Thus
$$
 \frac{U'(r)}{2r}=\frac12\int_0^1 t^2(\Delta U)(tr)\,dt
$$
is nonincreasing. Since $b/2>1$, $W$ is strictly convex in $r^2$. With $W(0)<0=W(1)$ it is strictly negative inside and strictly positive outside the unit sphere. The sign of $\delta$ matches this sign wherever nonzero, giving the desired inequality with strictness for every other occupation. This also explains why merely changing the shape of the filled region cannot yield the [correlation improvement](packets.md).
