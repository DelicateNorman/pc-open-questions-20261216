# Radial lower bound for arbitrary real potentials

Let $p>2$ be finite and $0<\lambda<1$. Put $h=\log(1/\lambda)$, $C_p=p^p/(p-1)^{p-1}$. We use free mass one and the Lorentz scalar sign convention of [Gontier–Van Den Bosch](https://arxiv.org/abs/2610.36240v1). Suppose that $V=V(r)\in L^p(\mathbb R^2;\mathbb R)$ has a spectral point $E$ with $|E|\le\lambda$ for
$$
 H_V=-i\sigma_1\partial_x-i\sigma_2\partial_y+(1-V)\sigma_3
$$
on $H^1$, with the usual Pauli matrices. This is an eigenvalue in the gap since the essential spectrum starts at absolute value one. Denote the cost $\int |V|^p$ by $A$. We prove
$$
 \liminf_{\lambda\downarrow0}\frac{\lambda A}{h}\ge\pi C_p
$$
along any such family. Translation of the center is immaterial. We may assume $A\le\pi C_p h/\lambda$; otherwise the bound is already attained.

## All angular channels and both energy signs

Take a nonzero angular component of an eigenfunction, written
$r^{-1/2}(f(r)e^{i k\theta},\, i g(r)e^{i(k+1)\theta})^T$ with integer $k$. Angular Fourier projection preserves $H^1$, and substitution gives, with $\kappa=k+1/2$ and $M=1-V$,
$$
 f'=(\kappa/r) f-(E+M)g,\qquad
 g'=(E-M)f-(\kappa/r)g .
$$
If $\kappa<0$, exchange $f,g$ and replace $(\kappa,E)$ by $(-\kappa,-E)$. Thus $\kappa\ge1/2$. Take a nonzero real or imaginary part of the radial pair. The components are locally absolutely continuous on $(0,\infty)$, square integrable in $dr$, and never vanish simultaneously by uniqueness for a linear system with locally integrable coefficients. At zero they tend to zero: each unscaled radial coefficient grows at most as $O(1+\sqrt{|\log r|})$ by weighted Cauchy–Schwarz on its radial derivative.

Set $x=f+g$, $y=f-g$, $b=\kappa/r$. Then
$$
 x'=-Mx+(b+E)y,\quad y'=My+(b-E)x,\qquad
 (xy)'=(b-E)x^2+(b+E)y^2 .
$$
In particular $xy>0$ for $0<r<\kappa/\lambda$. The ratio $w=x/y$ there is positive and wherever finite satisfies
$$
 w'=2(V-1)w+(b+E)-(b-E)w^2 . \tag{1}
$$
No sign assumption on $V$ was made.

## A small ratio at large radius

Fix $0<\eta\le1/10$. On the annular interval
$$
 [(1-2\eta)\kappa/\lambda,(1-\eta)\kappa/\lambda]
$$
we have $b\pm E\ge\eta\lambda$ and $b+|E|\le3\lambda$. The cost assumption implies the unweighted integral of $|V|^p$ here is at most $C_p h/[2(1-2\eta)\kappa]$. For small enough $\lambda$, partition from the left into intervals of length $D=1+2h$, ignoring the remainder. At least $\eta\kappa/(2\lambda D)$ full intervals fit. On one of them the integral of $|V|$ is at most one: by averaging and Hölder its $p$th power is bounded by
$$
 \frac{C_p h\lambda D^p}{(1-2\eta)\eta\kappa^2}\longrightarrow0.
$$
This is uniform in the channel.

On the first unit of that interval, $u=1/w$ satisfies
$u'\ge -2|V|u+\eta\lambda-3\lambda u^2$.
While $u\le1$ the last two terms combined with the positive $2u$ of the exact equation give $u'\ge-2|V|u+\eta\lambda$ for small $\lambda$. More explicitly, $2u-3\lambda u^2\ge0$ there. Integrate from the start if $u$ stays below one, or from the last crossing of one if it ends below after reaching one. In both cases the final $u$ is at least $e^{-2}\eta\lambda$, and the same holds if it ends above one. On the remaining length $2h$ use $w'\le2(|V|-1)w+3\lambda$. The integrating factor estimate at its right endpoint $r_*$ yields
$$
 w(r_*)\le e^{4-4h}/(\eta\lambda)+\tfrac32 e^2\lambda .
$$
Thus $w(r_*)<\lambda^{1-\eta}$ for sufficiently small $\lambda$.

## The necessary crossing

Past $r_*$, $b+|E|\le3\lambda$. The ratio must attain $|w|=\lambda^{-1+\eta}$. A zero of $y$ forces a crossing first. Otherwise, if the threshold is never reached, then
$$
 (\log|y|)'\ge 1-|V|-3\lambda^\eta .
$$
Its integral grows linearly at infinity by $V\in L^p(dr)$ on that tail. This contradicts square integrability.

Between the last hit of $\lambda^{1-\eta}$ in modulus and the first hit of $\lambda^{-1+\eta}$, (1) gives
$$
 (\log |w|)'\le2(V-1)+6\lambda^\eta.
$$
This works for either sign of $w$. Writing $d=1-3\lambda^\eta>0$ and using the elementary sharp inequality
$|v|^p\ge C_p d^{p-1}(v-d)_+$ (minimize the ratio at $v=pd/(p-1)$), we obtain
$$
 A\ge 2\pi r_* C_p d^{p-1}(1-\eta)h
 \ge \frac{\pi C_p h}{\lambda}(1-2\eta)(1-\eta)(1-3\lambda^\eta)^{p-1}.
$$
First let $\lambda\downarrow0$, then $\eta\downarrow0$. This gives the asserted radial bound without assuming that a minimizer exists within a fixed channel.
