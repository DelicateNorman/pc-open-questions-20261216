# Edge quasimodes without a fixed-shape approximation

Use free mass one and write $0<a=1/(p-1)<1$. On the [belt](geometry.md) take $V=1+a$ inside and zero outside. Also consider a circular annulus of thickness $W$ with the same potential, using its outer circle of radius $r>2W$ for the curve. In both cases the mass $M=1-V$ is one on the exterior normal strip and $-a$ on the interior strip. The normal map for the circle is injective there.

For a counterclockwise curve with tangent angle $\theta(s)$, inward normal $n$, length $\ell$, and Jacobian $J=1-\kappa t$, use
$$
 U=e^{-i\theta\sigma_3/2},\quad k=\pi/\ell,\quad
 \chi=2^{-1/2}(1,1)^T .
$$
The sign change of $U$ after one turn cancels that of $e^{iks}$. On each sheet of $X(s,t)=\Gamma(s)+tn(s)$ set
$$
 \psi_{\rm sheet}= U J^{-1/2} e^{iks} \chi\, f(t)\eta(t),
 \qquad
 f(t)=\begin{cases} e^t&t\le0,\\e^{-at}&t>0.\end{cases}
$$
The cutoff $\eta$ is one on $[-W+1,W-2]$, zero outside $[-W,W-1]$, and linear in the intervening unit intervals. Sum the sheet values at each image point, taking zero elsewhere. This gives a compactly supported $H^1$ spinor: locally each sheet has Lipschitz coefficients and zero trace at its strip ends, and multiplicity is at most two. One can also use a finite partition of unity on the compact collar into injective charts and sum their pushforwards. The partition derivatives then cancel.

For the sign of the connection, in the rotating frame the differential part is
$$
 -i\sigma_1 J^{-1}(\partial_s-i\kappa\sigma_3/2)-i\sigma_2\partial_t .
$$
Here $U\sigma_1 U^\dagger$ points along the tangent, $U\sigma_2 U^\dagger$ along the normal. Since $\sigma_1\sigma_3=-i\sigma_2$, the connection cancels the normal derivative of $J^{-1/2}$. The remaining transverse equation is $f'=Mf$ because $\sigma_1\chi=\chi$. The calculation is valid a.e., with no jump of the spinor at the mass wall. After removing the common unitary, phase and $J^{-1/2}$, the residual $(H_V-k)\psi_{\rm sheet}$ is
$$
 k(J^{-1}-1) f\eta\,\chi
 -i\sigma_1\chi\, \frac{t\kappa'}{2J^2}f\eta
 -i\sigma_2\chi\, f\eta'.
$$
For context see [Aoki–Fukaya](https://arxiv.org/abs/2203.03782v3) on the circular spin connection. No estimate for a fixed interface is being extrapolated to the degenerating belt.

## Residual and gap

On $-1<t<0$ there is just one sheet: a second one would have to be exterior too, and the outward normals of opposite graphs move apart vertically. Thus $\|\psi\|^2\ge\ell\int_{-1}^0 e^{2t}dt>\ell/4$. Write $T=\int_{\mathbb R} t^2 f^2\,dt=(1+a^{-3})/4$. Sum the residuals on the sheets, bounding the squared norm by multiplicity times the sum of squares, then use $J\ge1/2$ and $(x+y+z)^2\le3(x^2+y^2+z^2)$. The Jacobian cancels in each integral. This gives
$$
 \frac{\|(H_V-k)\psi\|^2}{\|\psi\|^2}
 \le 24\left[
 2e^{-2a(W-2)}
 +\frac{4T}\ell\left(k^2\int\kappa^2 ds+\int|\kappa'|^2 ds\right)
 \right]. \tag{1}
$$
In particular no cutoff at half the thickness is required. The spectral theorem bounds the distance from $k$ to the spectrum by the square root of (1).

## Scaling

Fix $\epsilon>0$; let $h=\log(1/\lambda)$ and $W=(1+\epsilon)h/a$. For the circle take $r=(1+\epsilon)/(2\lambda)$, so $k=\lambda/(1+\epsilon)$ and the bracket is $o(\lambda^2)$ since $\kappa=1/r$ and $\kappa'=0$. For the belt take
$$
 D=(1+\epsilon)\pi/(2\lambda),\qquad R=\lambda^{-2/5}.
$$
Now $k\le\lambda/(1+\epsilon)$ and the bracket is again $o(\lambda^2)$: in particular $1/(\ell R^3)=O(\lambda^{11/5})$. Hence the absolute spectral gap is at most $\lambda$ for both constructions once $\lambda$ is small.

The annulus has area at most $2\pi r W$; the belt has area at most $DW+4R^2$ with $R^2=o(h/\lambda)$. Since $(1+a)^p/a=C_p$, the costs divided by $C_p h/\lambda$ have limsups at most $\pi(1+\epsilon)^2$ and $\pi(1+\epsilon)^2/2$ respectively. Let $\epsilon\downarrow0$ in these bounds for the infima. The annulus matches the [radial lower bound](radial.md); global sharpness of the belt bound is the question.
