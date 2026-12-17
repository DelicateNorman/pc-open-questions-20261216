# A solution with stick, slip and separation for every finite positive coefficient

This is a check of the [formulation](statement.md) and signs using manufactured data that depend on $f$. It does not give existence for arbitrary data. Choose coordinates as in [the half-space calculation](elasticity.md), with $\rho=x^2+y^2$. Fix a sufficiently small $h>0$ that a closed cylinder $\rho\le1/4$, $0\le z\le h$ fits on the body side of the patch, away from all other boundary. Set
$$
 p=(1-4\rho)_+^3,\quad q=f p [1-(1-8\rho)_+^3],\quad
 w=(8\rho-1)_+^3 e_1,\quad g=(4\rho-1)_+^3 .
$$
In the cylinder set
$$
 u=-z(1-z/h)^3(q/\mu,0,p/(\lambda+2\mu))
$$
and extend by zero elsewhere. The cubics give $C^2$ matching. Choose $F=-\operatorname{div}\sigma(u)$, an $L^2$ body load, and $T=0$. On the patch the trace is zero and the outward traction is $(q,0,p)$, with scalar normal component $-p$. The gap $g-u_n=g$ is nonnegative and complementary to $p$.

For $\rho<1/8$ there is stick and $0\le q<fp$; for $1/8<\rho<1/4$ the slip is opposite to $e_1$ and $q=fp$; outside there is separation with zero traction. Thus $-q e_1$ is a subgradient of $fp|\cdot|$ at $u_t-w$. Integration by parts gives stationarity in the convex frozen functional. At the two transition circles the non-strict conditions also hold. The [symbolic checks](example.py) include $f=7$ with $\lambda=\mu=1$, above both sufficient cutoffs.
