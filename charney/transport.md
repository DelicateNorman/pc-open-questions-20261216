# Temperature-compatible differences and a dissipation identity

Use smooth real mean-zero solutions on the flat $2\pi$-periodic square with coordinates $(x,z)$, $e_z=(0,1)$:
$$
u_t+(u\cdot\nabla)u+\nabla p=\nu\Delta u-\mu u+\beta\theta e_z,\quad
\nabla\cdot u=0,\quad
\theta_t+u\cdot\nabla\theta=\kappa\Delta\theta+\gamma u_z .
$$
Here $u_z$ denotes the vertical **component**. The constants $\nu,\kappa,\mu,\beta,\gamma$ are strictly positive. This is the velocity version of [Fossella et al., (1)](https://arxiv.org/pdf/2611.04795v1), using ordinary Laplacians, with $\beta$ the buoyancy coefficient. Our claims concern exact observations, not convergence of their filter.

Let $u_1,u_2$ share $\theta$, and set
$$
U=(u_1+u_2)/2,\quad w=u_1-u_2,\quad S=z-\theta/\gamma\pmod{2\pi},
\quad g=\nabla S,\quad b=Jg,\quad A=|g|^2,\quad H=\Delta S,
$$
where $J(v_x,v_z)=(-v_z,v_x)$. Use any local lift to differentiate the circle-valued $S$. Put $D_t=\partial_t+U\cdot\nabla$, $D_v=v\cdot\nabla$ for spatial vectors $v$, and $\operatorname{curl}v=\partial_x v_z-\partial_z v_x$. Then
$$
D_t S=\kappa H,\qquad w\cdot g=0,\qquad
D_t w+D_w U+\nabla\pi=\nu\Delta w-\mu w .
$$
In particular a temperature-compatible error must be tangent to the **total** temperature, not just to $\theta$. In every regular flow box it is $w=f(S,t)b$ because incompressibility gives $D_b f=0$ for its local scalar multiplier.

## When the foliation is regular

Suppose $g$ never vanishes on a time interval. Each fiber $S=s$ is a single closed curve. Indeed at any fixed time the flow of $g/A$ transports the fibers one-to-one as $s$ increases. Its return after $2\pi$ permutes the finitely many components of one compact fiber transitively by connectedness of the torus. A closed vertical coordinate loop has $S$-degree one. Transporting its points back along that flow to its starting fiber shows the component containing its starting point is fixed by the return permutation. Thus there is only one component. The multiplier $f$ is therefore single-valued on the circle and smooth in $(s,t)$ by local sections.

Use ordinary Lebesgue area and arc length. Write
$$
M(s,t)=\int_{S=s}\frac{d\ell}{|g|},\qquad P(s,t)=\int_{S=s}|g|\,d\ell .
$$
By coarea these are the pushforward densities of area and $A$ times area. They are smooth by the submersion property. In particular
$$
\int_{\mathbb T^2} a(S,t)A\,dx\,dz=\int_0^{2\pi}a(s,t)P(s,t)\,ds .
$$
For any smooth periodic $\phi$ the heat equation gives
$$
\frac{d}{dt}\int\phi(S)=\kappa\int\phi'(S)\Delta S=-\kappa\int\phi''(s)P(s,t)\,ds ,
\qquad M_t=-\kappa P_{ss}.
$$
Here and below an integral with no domain or differential denotes area integration. The minus sign comes from integration by parts, not a heat equation for $M$.

## Eliminating the unknown advection

Since $U$ is incompressible, $-J(\nabla U)^t=(\nabla U)J$ in two dimensions (Jacobian acting on column vectors). Thus
$$
D_t b=D_b U+\kappa J\nabla H .
$$
Test the momentum difference by the divergence-free vector $\eta(S)b$ with $\eta$ an arbitrary smooth periodic scalar. In $\frac d{dt}\int w\cdot\eta b$, the term $-\eta b\cdot D_w U$ cancels $w\cdot\eta D_b U$ pointwise. The rest of the material derivative of the test is $\kappa J\nabla(\eta H)$. With $\zeta=\operatorname{curl}w=f'A+fH$, and primes denoting $s$ derivatives, integration by parts gives
$$
\int_0^{2\pi}\eta\,\partial_t(Pf)\,ds
=-\nu\int\zeta\,[\eta'A+r\eta H]-\mu\int_0^{2\pi}\eta P f\,ds,
\qquad r=1+\kappa/\nu .
$$
Indeed $\int w\cdot J\nabla h=-\int\zeta h$ and $\Delta w=J\nabla\zeta$. Allowing all periodic $\eta$, including constants, avoids an undetermined integration constant. This identity is exact for two solutions, without linearization.

At **each fixed time** choose $\eta=|f|^{r-1} f$ in this identity (a $C^1$ test, admissible by approximation). Set $p=r+1$, $E(t)=\int_0^{2\pi}P |f|^p ds$. Then
$$
\boxed{\quad E'+p\mu E+p\nu r\int |f(S,t)|^{r-1}\zeta^2
= -r\int_0^{2\pi}P_t|f|^p ds .\quad}
$$
The power is selected by $\eta'A+r\eta H=r|f|^{r-1}\zeta$. The temporal term follows by differentiating $Pf$, **not** just $f$. No division by $f$ at its zeros is involved.

## Consequences on entire bounded trajectories

Assume the two solutions are uniformly bounded in $H^2$ for all real times, and that $S$ is a submersion with $M$ uniformly bounded. Then $E$ is uniformly bounded. Indeed $P M\ge(2\pi)^2$ by Cauchy–Schwarz: every fiber has length at least $2\pi$, since for each $x$ the vertical loop maps onto the circle. Also
$$
|f(s,t)| P(s,t)=\left|\int_{S=s}\frac{w\cdot b}{|g|}\,d\ell\right|
\le \|w\|_\infty\sqrt{PM}.
$$
Use the uniform Sobolev bound on $\|w\|_\infty$, and $\int P\,ds=\int A$ uniformly bounded.

If $M(s,t)$ is independent of time, then $P=P(t)$ is independent of $s$. Since $P$ is bounded above, multiplying the boxed inequality by $P^r$ gives
$$
(e^{p\mu t}P^r E)'\le0.
$$
Send the starting time to minus infinity. This proves $E=0$, hence $w=0$. **No** smallness of $U$ or restriction on the ratio $\kappa/\nu$ is needed.

More generally put $\bar P(t)=(2\pi)^{-1}\int P(s,t)\,ds$ and $d(t)=\max_s[-\partial_t\log(P(s,t)/\bar P(t))]$. If
$$
\liminf_{T\to\infty}\frac1T\int_{-T}^0 d(t)\,dt<\frac{p\mu}{r},
$$
then again $w=0$. Indeed $(\bar P^r E)'\le(r d-p\mu)\bar P^r E$. For any fixed end time, integrate this bound starting at $-T$ along a subsequence giving a strictly negative average exponent; changing the fixed end time changes the integral by a fixed constant. The right side vanishes in the limit. This condition measures changes in shape of the observed level density, not the strain of the unobserved velocity. The right-hand side of the boxed identity has no sign in general. We have not shown that the observed fields of all complete bounded trajectories obey this criterion.

See [regularity of the fibers](fibers.md) for why the stationary-distribution result only assumes a bounded density for the distribution of $S$, and why a time-independent temperature needs no regular-value assumption at all.
