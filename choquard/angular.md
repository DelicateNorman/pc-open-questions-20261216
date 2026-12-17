# Removing the nonradial sectors

Use the notation of [continuation.md](continuation.md). This is the angular comparison from [Fan–Li–Zhang §4.3](https://arxiv.org/pdf/2611.02980v1) and the ground-state identity of [Xia–Zhang–Zhang (8.10)](https://arxiv.org/pdf/2611.05138v1), with the details needed for the whole subquadratic range. There is no need to assume exponential tails, or that the origin of the essential spectrum is the same as for $p\ge2$.

By the cited regularity and symmetry inputs, $u$ is smooth and strictly radially decreasing with $u'(r)<0$ for $r>0$ and $\partial_j u\in H^1$. Translation implies $L\partial_j u=0$: one may differentiate in distributions, since translations are differentiable in $H^1$ on $H^2$, $u\mapsto |u|^p$ is differentiable from $L^s$ to $L^r$ with the exponents of [continuation.md](continuation.md), and $u$ stays away from zero on each compact set. The Picone bound and HLS give continuity of the form on all of $H^1$.

Use real orthonormal spherical harmonics. The angular operator with kernel $I_\alpha(r\theta-s\omega)$ acts on harmonics of degree $\ell$ by a scalar $K_\ell(r,s)$, now using $r,s$ for positive radii. For **distinct** radii,
$$
K_0(r,s)>K_1(r,s)>K_2(r,s)>\dots>0 .
$$
Indeed put $\nu=d/2-1$ and $b=(d-\alpha)/2$. Integrate the Gaussian representation of the power kernel and apply the Funk–Hecke formula for the exponential (equivalently the heat kernel formula in Fan–Li–Zhang §4.3):
$$
K_\ell(r,s)=\frac{c_{d,\alpha}(2\pi)^{d/2}}{\Gamma(b)}
\int_0^\infty t^{b-1}e^{-t(r^2+s^2)}
(2trs)^{-\nu} I_{\nu+\ell}^{\rm Bessel}(2trs)\,dt .
$$
All orders are positive by the power series. For $\mu\ge\nu$ and $z>0$, the ratio $I_{\mu+1}^{\rm Bessel}(z)/I_\mu^{\rm Bessel}(z)$ is the mean of $x$ under the weight $e^{zx}(1-x^2)^{\mu-1/2}$ on $(-1,1)$, by differentiating the integral for $z^{-\mu}I_\mu^{\rm Bessel}(z)$. It is strictly between zero and one. No value at $r=s$ is required: the diagonal can be singular when $\alpha\le1$. All double forms below converge absolutely by HLS (bound the absolute kernel using degree zero and the absolute radial profiles).

Let $d\mu(r)=r^{d-1}dr$, $w(r)=-u'(r)>0$, and $c_\ell=\ell(\ell+d-2)$. The form of $L$ on a normalized harmonic with radial coefficient $h$ is
$$
Q_\ell(h)=\int\left[|h'|^2+\left(1+\frac{c_\ell}{r^2}-aV\right)h^2\right]d\mu
-p\iint K_\ell(r,s)(u^ah)(r)(u^ah)(s)d\mu(r)d\mu(s).
$$
The degree-one weak equation for $w$ follows from the translations. For smooth $h$ supported compactly in $(0,\infty)$ test it by $h^2/w$ and subtract to get
$$
Q_1(h)=\int w^2|(h/w)'|^2\,d\mu
+\frac p2\iint K_1(r,s)(u^a w)(r)(u^a w)(s)
\left(\frac{h(r)}{w(r)}-\frac{h(s)}{w(s)}\right)^2d\mu(r)d\mu(s).
$$
Such tests are dense in the degree-one form space: cut off at zero and infinity, bounding the inner cutoff error by a constant times the integral of $h^2/r^2$ over a shrinking annulus, and smooth away from the ends. Thus $Q_1\ge0$ by continuity. If equality holds, local convergence on every compact subinterval forces $(h/w)'=0$, so $h$ is a constant times $w$. For $\ell\ge2$ replacing $h$ by its absolute value cannot increase the form, and
$$
Q_\ell(h)\ge Q_1(|h|)+(c_\ell-c_1)\int h^2/r^2\,d\mu>0
$$
for nonzero $h$, by the kernel comparison. Different harmonics decouple by the same angular formula and orthogonality, so the only possible kernel outside translations is radial. This argument does not rule out a radial zero mode.
