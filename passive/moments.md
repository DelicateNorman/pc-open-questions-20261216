# Two necessary tests at zero frequency

Assume the full traces coincide. By [continuation](continuation.md) the odd parts $W_j$ are nonzero analytic germs. Their first nonzero Taylor terms have the same odd degree $\ell$ and the same harmonic coefficient $P$: the equation makes the leading coefficient harmonic, and equality outside $B$ fixes such a coefficient everywhere. All coefficients are real for real sources. If the weighted source mass is nonzero, $P$ is the constant $-\int n_jf_j/(2\pi)$ by the first derivative of $G_z$, so $\ell=1$.

Write $W_j=z^\ell(P+z^2 p_j+O(z^4))$. Then $\Delta p_j=n_j P$ and $g=p_1-p_2$ vanishes in the exterior. In fact it vanishes in a collar since $\Delta g=d P$ with $d=n_1-n_2$ compactly supported. Green's formula gives
$$
 \int_B dP h=0\quad(\Delta h=0),\qquad
 \int_B g(n_1+n_2)P=0 .
$$
For the first identity integrate $\Delta g$ against $h$; for the second, the matched homogeneous equations give $\int_B dW_1W_2=0$ by their boundary pairing. Take the coefficient of $z^{2\ell+2}$ and integrate $\Delta g$ against $p_1+p_2$.

When the mass is nonzero the first condition is the harmonic moment obstruction of Knox–Moradifam [1]. In addition the unique compactly supported Poisson potential $G$ with $\Delta G=d$, if it exists, must obey $\int_B G(n_1+n_2)=0$ (divide the second test by $P^2$). This excludes any nonzero one-signed $G$, regardless of the sign of $d$. A [flat-layer example](flat.md) passes both of these speed-only tests but fails full-data equality.
