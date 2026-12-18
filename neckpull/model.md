# The field on the neck

Here and in the companion notes we submit arguments for review. We work with the local interfacial problem, not a closed, mechanically varied vesicle.

## Normalization

Put $s=a\sinh t$, $r=\sqrt{a^2+s^2}=a\cosh t$. A catenoid has meridian $(r,at)$ and metric $ds^2+r^2d\theta^2$. Use the symmetric mixing energy in [Xie and Ma, (S3)](https://arxiv.org/pdf/2612.26022v1), in thermal units, dropping fixed overall factors. Write $\phi=(1+mu)/2$ with $0<m<1$ and $\chi/(k_BT)=2b$, $b=\operatorname{atanh}(m)/m$. Then the two coexistence values are $u=\pm1$. Subtract the well value and divide by $m^2(b-1)$. The gradient coefficient is $1/2$ when lengths are measured in units $\sqrt{\Lambda/(2k_BT(b-1))}$. The negative derivative of the potential is
$$
 f(u)=\frac{bu-\operatorname{atanh}(mu)/m}{b-1},\qquad
 V(u)=\int_u^1 f(v)\,dv.
$$
At $m=0$ use the limiting $f=u-u^3$. This is the quartic model, not a nonzero physical phase contrast at the critical point. In both cases
$$
 f(u)=u(1-\sum_{j\ge1} c_j u^{2j}),\qquad
 c_j=\frac{m^{2j}}{(2j+1)(b-1)},\qquad \sum c_j=1,
$$
with $c_1=1$ and all others zero for the quartic. Thus $g=f/u$ decreases from 1 to 0, $g\ge 1-u^2$ and $(1-u^2)^2/4\le V(u)\le (1-u^2)/2$ on $[0,1]$. The map $z\mapsto V(\sqrt z)$ has second derivative at least $c_1/2$.

## The minimum

Let $E$ be the half energy per radian, with $u(0)=0,\ u(+\infty)=1,\ 0\le u\le1$, locally absolutely continuous:
$$
 E=\inf \int_0^\infty r\left(\frac{u'^2}2+V(u)\right)ds
 =\inf \int_0^\infty \left(\frac{v_t^2}2+a^2\cosh^2t\,V(v)\right)dt,\quad v(t)=u(a\sinh t).
$$
A finite comparison is $\tanh(s/\sqrt2)$. Replacing a competitor by its running maximum never increases either term (its derivative vanishes off contact and equals the original derivative a.e. on contact). A monotone minimizing sequence has a locally uniformly convergent subsequence by the gradient bound. Lower semicontinuity on compact intervals and exhaustion give finite energy, hence limit 1 at infinity by monotonicity. Uniqueness follows by interpolating $u^2$: the kinetic term is convex in the squared field and its derivative by Cauchy–Schwarz, and the potential is strictly convex in that field. Equivalently interpolate by the Euclidean norm of two weighted profiles, which also handles zeros.

The minimizer is unconstrained for compactly supported perturbations away from the fixed endpoint: extend $V$ evenly and by zero outside the wells (a $C^1$ extension), take the absolute value and clip. Consequently
$$
 (r u')'=-r f(u).
$$
Local ODE uniqueness at either constant state and monotonicity give $0<u<1$ inside and $p=u'>0$ including at zero. Also $p'=-s p/r^2-f(u)<0$ inside. The derivative of $p^2/2-V$ is $-s p^2/r^2$, and its limit at infinity is zero. Thus $p\ge \sqrt{2V}\ge (1-u^2)/\sqrt2$, so $u\ge\tanh(s/\sqrt2)$. This and decreasing $p$ give exponential tails for $1-u,p$ and by the equation for their derivatives at each fixed $m<1$.

## Why pinning is enough for the value

Even if the field on the whole catenoid may take values in $[-1,1]$ with opposite end limits and no prescribed zero, the minimum full energy per radian is $2E$. First work on one full meridian in $t$. Choose any zero, take absolute values with the appropriate sign on each side, and use the running maximum of the magnitude moving away from it. This gives a nondecreasing competitor without increasing the energy. For a minimizing sequence the zeros stay bounded: the uniform $L^2$ derivative bound gives a fixed length interval about each zero where the magnitude is at most $1/2$, and $\cosh^2t$ there would otherwise diverge. Local compactness as above gives a minimizer with both correct limits. Clipping as before gives the equation $v_{tt}=-a^2\cosh^2t\, f(v)$. ODE uniqueness and the signs of $v_{tt}$ on the two sides of zero give $v_t>0$ in the interior.

Let $\tau(y)$ be its inverse, $-1<y<1$. The kinetic term is $\int_{-1}^1 (2\tau')^{-1}dy$. By writing $V(v)=\int_{|v|}^1 f(y)dy$, the potential term is
$$
 a^2\int_0^1 f(y)\int_{\tau(-y)}^{\tau(y)}\cosh^2 t\,dt\,dy.
$$
Replace $\tau$ by its odd part. The paired slopes are averaged, so kinetic energy does not increase. Each interval of integration is centered with its length unchanged, which minimizes the inner integral. This proves the value by comparison with odd reflection of the half minimizer. For angular dependence, assume the stated limits along almost every meridian. Apply this lower bound on each, dropping a nonnegative angular gradient term. The radial construction attains it.

This is not a model with a fixed amount of protein on a closed vesicle. The two infinite ends specify the phases; there is no additional constraint on the mass of an interfacial excess.
