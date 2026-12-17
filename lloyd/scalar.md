# The two scalar identities

These are the changes of variables from Sabot [1, Lemma 4], in
[our units](statement.md). They explain both the singular point in the
strong-pinning argument and the finite certificate. Take $e,t,k>0$,
$f\in\mathbb R$, $D=(e+t)^2+f^2$. For a standard Cauchy $V$,
$$
 \mathbb E\left(\frac{e}{e^2+(f+tV)^2}\right)^p
 =\left(\frac eD\right)^p
 \mathbb E\left(1-\frac{t}{e+t}
 \chi\left(\frac{D U}{(e+t)^2}\right)\right)^{-p}.
$$
Indeed write the denominator to power $-p$ using
$z^{-p}=(\sin(\pi p)/\pi)\int_0^\infty s^{-p}/(s+z)\,ds$.
With $q=\sqrt{e^2+s}$, the average reciprocal is
$(t+q)/(q((t+q)^2+f^2))$ by convolution of centered Cauchy densities
(scales add by their exponential characteristic functions).
Take $u=((q+t)^2+f^2)/D-1$; then the reciprocal times $ds$ becomes
$du/(1+u)$ and $s/D=u[1-t\chi(Du/(e+t)^2)/(e+t)]$. This gives
the stated law of $U$.

For the scalar field $Y=k/D_0$ with Schur pivot $D_0$ at pin $k$
as in [the pinned field](pinned.md),
$$
 \mathbb E(1+tY)^p
 =\mathbb E\left(1-\frac{t}{1+t}
 \chi\left(\frac{2t T}{k(1+t)^2}\right)\right)^{-p}.
$$
The negative log Laplace transform of $1+tY$ at $s$ is
$J(s)=s+k(\sqrt{1+2st/k}-1)$ by changing the scalar pin.
In the fractional-power integral integrate by parts: both boundary
terms vanish since $J(s)=O(s)$ at zero and $s^{-p}$ vanishes at
infinity. This gives the integral of $e^{-J(s)}J'(s)s^{-p}/\Gamma(1-p)$.
Use $v=J(s)$, for which
$s=v[1-t\chi(2tv/(k(1+t)^2))/(1+t)]$ by solving the quadratic.

At $H=0$ take $e=1$, $f=0$, $k=2rt/(1+t)^2$ and divide the Cauchy
moment by $b_t^p=(1+t)^{-2p}$.
