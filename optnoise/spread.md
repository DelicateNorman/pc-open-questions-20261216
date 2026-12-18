# A diffusive moment estimate for one column

Work on the infinite alternating lattice, or in a cone fitting inside the circuit. Fix any input site with first center $x$. Write $w_r(y)$ for the squared column norm entering the gate at $y$ after $r$ completed layers. For each fixed real $p\ge1$,
$$
 \|w_r(y)\|_p\le C_p(r+1)^{-1/2}\exp[-c_p(y-x)^2/(r+1)]. \tag{1}
$$
Constants can change between lines. The same bound applies to a single outgoing site up to a bounded shift. The scalar mass dynamics here is for one fixed column only.

**Proof.** By uniform splitting as in [the mean calculation](mean.md), $Ew_r$ is the ordinary simple walk kernel. This has the displayed bound by the central binomial bound and the ratios of successive masses away from the center (multiply $(r-j)/(r+j+2)$ for successive nonnegative displacements $j$ of the correct parity, using $1-v\le e^{-v}$).

For an integer $m>p$, $Ew_r(y)^m$ is an $m$-walker transition probability from $(x,\ldots,x)$ to $(y,\ldots,y)$, using the same environment for all labeled walkers. For a prescribed labeled step, if a center has $a$ walkers leaving left and $b$ leaving right, its factor in the transition kernel $K$ is
$$
 \int_0^1 v^a(1-v)^b\,dv=\frac{a!b!}{(a+b+1)!}.
$$
The kernel on tuples of common parity is reversible with respect to
$\mu(\mathbf x)=\prod_z (n_z+1)!$, where $n_z$ counts walkers at $z$. Indeed after multiplying by $\mu$, the remaining factorials are those of directed edge counts, interchanged under reversal. Both $\mu$ and its inverse are bounded for fixed $m$. Every allowed step has probability bounded below by a positive constant depending only on $m$.

For clarity, here is the full heat-kernel argument. On either parity sublattice, rescaled to $\mathbb Z^m$, $J=K^2$ is a nonnegative self-adjoint contraction in $\ell^2(\mu)$ (nonnegative also as a quadratic form). It dominates each directed nearest-neighbor edge by a constant, since one walker can travel twice in the same direction and the others return. Thus $\mathcal E(f)=\langle f,(I-J)f\rangle_\mu$ dominates the lattice sum of squared first differences. The usual Nash bound follows directly:
$$
 \|f\|_{2,\mu}^{2+4/m}\le C_m\,\mathcal E(f)\|f\|_{1,\mu}^{4/m}.
$$
Indeed for finitely supported $f$ split its Fourier integral on $[-\pi,\pi]^m$ at radius $R\le1$. The inside contributes at most $C_m R^m\|f\|_{1,\mu}^2$, the outside at most $C_m R^{-2}\mathcal E(f)$ since the difference symbol dominates squared frequency. Choose $R$ so the first bound is half the left squared norm (after norm comparison, increasing its constant to ensure $R\le1$).

For a point density $f=\delta_{\mathbf x}/\mu(\mathbf x)$ the mass stays one. Hence $v_j=\|J^j f\|_{2,\mu}^2$ satisfies
$v_j-v_{j+1}\ge \mathcal E(J^j f)\ge c_m v_j^{1+2/m}$
by $I-J^2\ge I-J$. Convexity of the negative power gives $v_{j+1}^{-2/m}\ge v_j^{-2/m}+c'_m$. Splitting the elapsed time in two and applying Cauchy–Schwarz to two such point densities gives $J^j(\mathbf x,\mathbf y)\le C_m(j+1)^{-m/2}$ uniformly; an extra initial step of $K$ costs nothing. Taking the $m$th root gives (1) without the exponential in $L^m$. Interpolating with the $L^1$ bound restores the exponential for every fixed finite $p$.
