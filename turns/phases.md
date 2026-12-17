# Removing the persistent-tie condition on a proper circular arc

Source notation: B. Shapiro, [arXiv:2611.09301v2](https://arxiv.org/pdf/2611.09301v2),
Definitions 10.1 and 10.3, Lemma 10.5 and Corollary 10.16. Work at
$\alpha>0$, $V(z)=e^{i(\varphi+\theta z)}$ with real $\varphi$ and
$0<\theta<2\pi$. The endpoints $v_0=V(0)$ and $v_1=V(1)$ are distinct.
The exclusion of an entire revolution is used below.

**Partial result for review.** On no open chart of regular energies can
two distinct histories have identically equal costs. In fact their gradient
vectors differ except possibly at roots of
$$
 2 E v_0 v_1-(E^2-4\alpha^2)(v_0+v_1)=0 .
$$
Here we exclude the real energy axis in addition to the exceptional
energies in §10.1, which is harmless for the open-set assertion.
This verifies the non-resonance hypothesis for the particular circular
potential of Corollary 10.16 and for all the arcs above. It does not
justify the switching estimate (Sw) on the other arcs.

## The ends and their phases

In the notation of §10, $E$ is non-real. The segment
$S=[E-2\alpha,E+2\alpha]$ avoids zero, so each crossing inverse
continues along it by the logarithm, with $\Omega=\mathbb C$ in (H2').
There are at most two crossings in the real interval, since $S$ cuts
the circle at most twice and the sampled arc is injective.
An inverse point over $w\in S$ has imaginary part
$-\log |w|/\theta$, on **every** sheet. Consequently each segment end
is eligible for at most one switch: it can only be reached from the
first circle intersection seen from that end. An intervening real
preimage even outside the sample interval disallows a switch.
We can discard the additional curves where either end itself is on
the circle. In particular, with two crossings the eligible ends must
be opposite and at different crossings. The real non-tangent crossings
and the sampled endpoints have no turning points on the original path.

Let $2\alpha\cos p=E-V(z)$ with $p$ continued along the original interval.
Write $\epsilon_j=\pm1$ for the signed root followed on each interval
in a history. With $D$ the dominant choice and $R$ the other, $DR$ and
$RD$ preserve the sign (the dominant root changes), while $DD$ flips
it and uses one switch. Consecutive $R$ are forbidden. At a flip let
$\epsilon$ be the incoming sign. The holomorphic phase of Lemma 10.5 is
$$
 \Phi=i\sum_j\epsilon_j\int_{x_j}^{x_{j+1}}p\,dz
 +2i\sum_{\rm flips}\epsilon
 \left(\int_{x_k}^{x_{k,t}}p\,dz-p_{k,t} x_{k,t}\right).
$$
In particular differences of real parts are minus twice differences of
costs. The subtraction uses the constant turning momentum $p_{k,t}\in\pi\mathbb Z$. Its derivative contribution cancels motion of the turn;
the two real-interval boundary terms at a flip cancel motion of the
crossing in the switch integral. At a turn $\partial_E p$ has an
integrable inverse square-root singularity. These differentiation rules
follow also by truncating the final segment and using the local coordinate
$\sqrt{z-x_{k,t}}$: the endpoint remainder after subtracting the constant
momentum is of order distance to power $3/2$. Thus $\Phi'$ is given by
the same signed integrals with $p$ replaced by $p_E$ and no endpoint terms.

## Endpoint test

Choose $\Delta=\sqrt{E^2-4\alpha^2}$ locally and put
$a=(E+\Delta)/(2\alpha)$, $b=1/a$. For $\zeta=e^{ip}$ write
$$
 J(\zeta)=\frac{\zeta-a}{a\zeta-1}.
$$
At fixed $E$ one has the differential identity
$$
 i\,p_E\,dz=-\frac1\theta\frac{dp}{E-2\alpha\cos p}
 =-\frac{i}{\theta\Delta}\,d\log J(\zeta).
$$
Indeed $2\alpha\sin p\,dp=i\theta V\,dz$ and
$p_E=-1/(2\alpha\sin p)$; using $V=-\alpha(\zeta-a)(\zeta-b)/\zeta$ gives
$d\log J=-\Delta\,d\zeta/(\zeta V)$ and the second equality. None of the paths meets a zero or pole of $J$,
as that would require $V=0$. Define $Y_j=J(e^{ip(j)})$ at $j=0,1$.
At a turning point $\zeta=\pm1$ and $J(\pm1)=\mp1$. On exponentiating
the signed integrals the crossing endpoint factors cancel, and all
turning factors occur to even powers. Thus
$$
 \exp(i\theta\Delta\Phi')=Y_1^{\epsilon_m}/Y_0^{\epsilon_0}.
$$
This is a necessary test for equal derivatives; no converse based
on a choice of logarithm is used.

Neither $Y_j$ is $\pm1$ at a regular energy. If exactly one boundary
sign differs, equality of derivatives is therefore impossible.
If both differ, equality requires $Y_1=\pm Y_0^{\pm1}$, and hence
$Y_1+1/Y_1=\pm(Y_0+1/Y_0)$. Direct substitution gives
$$
 Y_j+1/Y_j=\frac E\alpha-\frac{E^2-4\alpha^2}{\alpha v_j}.
$$
The plus case is excluded by $v_0\ne v_1$ and $\Delta\ne0$.
The minus case gives the displayed polynomial, which is nonzero
even for antipodal endpoints since $v_0v_1\ne0$.

## Equal boundary signs: recovering parity

The sign sequence fixes the word, since dominance is fixed along each
interval. With one crossing, different histories having the same boundary
signs can only be the two different ends for a $DD$ switch. With two
crossings the only such pair is DDD versus DRD, with two switches
versus none. In every
case there are exactly two unmatched switches and their ends are opposite.
This exhausts the possibilities by the eligibility observation above.

Now exponentiate **half the difference**, not the two full expressions.
The coefficients of original interval integrals in the difference divided
by two are integers. The switch integrals have coefficients $\pm1$.
At each crossing their endpoint powers cancel those of the adjacent
intervals exactly as before, while the two boundary contributions
vanish because the signs agree. The two unmatched turning factors
give opposite signs, so that
$$
 \exp\left(i\theta\Delta(\Phi'_1-\Phi'_2)/2\right)=-1 .
$$
Hence the derivatives cannot agree in this case either. For holomorphic
phases equality of real gradients would imply equality of derivatives.
This proves the assertion. In particular the cited Corollary 10.16
applies without its additional tie hypothesis at $\varphi=-\pi/2$,
$\theta=3\pi/2$, assuming the switching results of that preprint.
