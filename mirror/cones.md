# A uniform bound on compact time intervals

We propose the following estimate for review. On any smooth slab, writing $K,J$ as in the [statement](statement.md),
$$
 K(t)=K(0),\qquad J(t)\le C\exp[C(K+K^2)t]J(0).
$$
Here $K=K(0)$. The estimate can be restarted at any time and uses no higher derivatives. We adapt the light-cone approach of Eardley–Moncrief, Klainerman–Rodnianski and Ghanem (references in the statement). The point here is to work across the mixed mirror and to estimate the initial spherical averages in an *integrated energy identity* rather than in sup norm.

Use the [double](double.md). Below $k=\|G\|_2=\sqrt2 K$ and $d(t)^2=\int (|D_t G|^2+|D_xG|^2+2|G|^2)=2J(t)^2$ on the full sphere. All Cauchy norms are spatial; $D_x$ denotes the three spatial derivatives. We work on $0\le t\le h\le 1/2$.

## Two fluxes

For a null generator $L=\pm\partial_t+\partial_r$ of either time orientation, complete the radial direction by two orthonormal angular directions $a,b$. Let $g_L(G)$ be the Euclidean length of
$$
 (G_{La},G_{Lb},G_{tr},G_{ab})
$$
and let $w_L(DG)$ be that of $(D_LG,D_aG,D_bG)$. The cone measure is $\sin^2 r\,dr\,d\omega$ with $r$ measured from the tip, and $d\omega$ unit sphere area. All cones below have ends on constant time slices in this slab.

The Maxwell stress tensor of $G$ is divergence free: its derivation uses only the two first-order equations and invariance of the color metric. Its time energy is $k^2/2$, so $k$ is constant. The wave energy density is half the integrand defining $d^2$; its balance law is
$$
 \partial_t e-\nabla^i\langle D_t G,D_i G\rangle
 =T:=\langle H,D_tG\rangle+\sum_i\langle[R_{ti},G],D_i G\rangle.
$$
This follows by commuting $D_t$ with each spatial derivative (the mixed geometric curvature is zero). There are no wall terms in either divergence law by continuity. Set
$$
 I=\int_0^h\int |T|,\qquad W=(d(0)^2+2I)^{1/2}.
$$
Then $d(t)\le W$. Integrating over solid cones gives
$$
 \|g_L(G)\|_{L^2(\mathrm{cone})}\le C k,\qquad
 \|w_L(DG)\|_{L^2(\mathrm{cone})}\le C W .
$$
Indeed the null flux densities are respectively $g_L^2/2$ and $(w_L^2+2|G|^2)/2$, by completing squares; bound the cap by the corresponding full slice and the signed error by $I$. This works also for a future cone from an initial point, taking its cap at time $h$.

Two cancellations hold for **each** generator:
$$
 |H|\le C |G|g_L,\qquad
 |T|\le C |G|\big(g_L |DG|+|G|w_L\big). \tag{1}
$$
To see the first, the kernel of $g_L$ consists of forms $L^\flat\wedge v$ with $v$ angular. The Hodge star preserves this space, so $R$ is of this type too when $G$ is. The contraction in $H$ then vanishes: the terms left after using nullness and transversality are proportional to $L_\mu L_\nu$ and cancel by antisymmetry. Expand around the kernel by orthogonal projection. For the commutation term in $T$, the angular derivatives are in $w_L$, while the radial coefficient is $R_{tr}$, bounded by $C g_L$. No cancellation between the two terms of $T$ is needed.

We will also use the unweighted estimate
$$
 \int_0^b\int_{S^2}|G|^2\,d\omega\,dr\le C W^2 \tag{2}
$$
along either such cone of radius $b$. On its cap slice, $b\int |G(b)|^2\,d\omega\le C W^2$. Indeed, apply the radial trace inequality on $[b/2,2b]$ (rescale the one-dimensional $H^1$ trace bound); the right hand side is bounded by $C\int_{\rm annulus} (b^{-2}|G|^2+|D_xG|^2)$, hence by $C W^2$ by Hölder, the scalar $H^1\to L^6$ embedding and $|\nabla |G||\le |D_xG|$. On the cone, integrate $\partial_r(r|G|^2)$ along each generator. The remaining integral is bounded by twice the square root of the left of (2) times $\|rD_LG\|_{L^2(dr\,d\omega)}\le C W$. This proves (2).

## A bound on the past cone

Write $s=\sin r,\ c=\cos r$. About a vertex $(t,x)$, use $L=-\partial_t+\partial_r$, $N=\partial_t+\partial_r$ on the backward cone (the time derivatives here act on the spacetime argument). On the two-form bundle let $\mathcal R$ denote the **total** curvature of $D$, including metric and gauge, and $\Delta_\omega^D$ the rough spherical Laplacian with the pullback connection, using the unit angular metric. Splitting the spatial rough Laplacian in polar coordinates gives
$$
 D_L D_N(sG)
 =s(G-H+\tfrac12\mathcal R_{LN}G)-s^{-1}\Delta_\omega^D G . \tag{3}
$$
In fact $D_LD_N=D_rD_r-D_tD_t+\mathcal R_{LN}/2$ on sections, $s''=-s$, and the product derivatives give $2c D_rG$. The geometric part of $\mathcal R_{LN}$ is zero, and $|R_{LN}|\le C g_L$.

Parallel transport a unit vector $e$ of the bundle from the vertex down each generator. Pair (3) with $e$ and integrate in $dr\,d\omega$. At radius zero $D_N(sG)$ tends to the vertex value; the other end has magnitude at most $|G_0(y)|+C t|DG_0(y)|$, where $y=\exp_x(t\omega)$, $G_0=G(0,\cdot)$ and $DG_0$ denotes **all spacetime** derivatives evaluated at time zero. The integral of the first group on the right of (3) is bounded by
$$
 C(h^{3/2}+k)W
$$
by (1), (2) and Cauchy–Schwarz with $\|s g_L\|_{L^2(dr\,d\omega)}\le Ck$.

For the angular term integrate by parts on the closed two-sphere. A unit angular parameter variation has spatial length $s$ and commutes with $L$. Differentiating transport gives
$$
 |D_\omega e(r)|\le C\int_0^r s(u)(1+g_L(u))\,du .
$$
Here one uses the bounded geometric curvature and $|R_{La}|+|R_{Lb}|\le Cg_L$, with zero initial variation. Thus
$$
 \|s^{-1}D_\omega e\|_{L^2(dr\,d\omega)}\le C(h^{3/2}+k)
$$
by the one-dimensional Hardy inequality $\|\frac1r\int_0^r f\|_2\le2\|f\|_2$ on $[0,t]$. The other factor $\|D_\omega G\|_{L^2(dr\,d\omega)}$ is bounded by $C W$ by wave flux.

These operations also apply at the seam. For a vertex off the seam, crossing rays are transverse (a great circle tangent to the equator stays in it). The ordinary transport ODE with continuous Lipschitz coefficients gives a Lipschitz angular section, piecewise differentiable; differentiating at a varying crossing time produces cancelling endpoint contributions because the coefficients agree. The angular integration by parts uses only this first derivative and matching $DG$. Exceptional angular sets of measure zero can be omitted. Vertices off the seam suffice.

Taking the supremum over initial unit vectors gives
$$
 |G(t,x)|\le C\left[
  (h^{3/2}+k)W+
  \int_{S^2_x}\big(|G_0(y)|+t|DG_0(y)|\big)\,d\omega_x
 \right]. \tag{4}
$$

## Use the estimate in the energy integral

Insert (4) for **one** factor of $|G|$ in (1) for $T$. We choose the null direction in the remaining factors *separately for each summand and each ray*. This is valid: $|T|/|G|$ (set to zero at zeros) satisfies the second bound in (1) with the prefactor $|G|$ removed, simultaneously for all directions.

* The constant term in (4) contributes at most $C h(h^{3/2}+k)W k W$ to $I$, using $|G||DG|$ for the other two factors.
* In the spherical terms change variables at fixed $t$ from $(x,\omega_x)$ to $(y,\omega_y)$ so $x=\exp_y(t\omega_y)$. This preserves $dx\,d\omega_x=dy\,d\omega_y$ by geodesic flow and velocity reversal. In particular, for fixed $y$ the $dt\,d\omega_y$ integration is along its forward cone **without** the area weight. Use $L$ along this forward ray.
* For the term with $|G_0(y)|$, use $|G||DG|$ again and Cauchy–Schwarz. The $L^2(dy\,dt\,d\omega_y)$ norm of $|G_0(y)||G(t,x)|$ is at most $C k W$ by (2); that of $|DG(t,x)|$ is at most $C\sqrt h W$ by the measure identity.
* For the term with $t|DG_0(y)|$, pair it first with $g_L(G)$, then with $w_L(DG)$, as prescribed by (1). The $L^2(dy\,dt\,d\omega_y)$ norms of these products are bounded respectively by $C d(0) k$ and $C d(0) W$ by the two flux bounds since $t\lesssim\sin t$. The complementary factors $|DG|$ and $|G|$ cost at most $C\sqrt h W$ and $C\sqrt h k$, respectively.

It follows that
$$
 I\le C(\sqrt h\,k+h k^2)\,W^2.
$$
For $k>0$ choose $h_*=\min(1/2,c_0/k^2)$ for a sufficiently small absolute $c_0>0$. For $h\le h_*$ we can absorb, giving
$$
 \max_{[0,h]}d(t)\le \big(1+C(\sqrt h\,k+h k^2)\big)d(0).
$$
On successive full steps the logarithmic cost per unit time is bounded by $C(k+k^2)$; one last shortened step costs a bounded factor. This proves the stated estimate including the trivial zero field. In particular it gives no uniform bound as $t\to\infty$ at fixed nonzero energy.
