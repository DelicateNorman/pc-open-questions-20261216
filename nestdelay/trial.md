# A trial bound for the simultaneous limit

Put $a=\sqrt{\delta}$ and consider $a\downarrow0$, $ma\to\infty$. We claim
$$
 \limsup \frac{-\log F_m(a^2)}{ma}\le\frac32 .
$$
Indeed the [radial bound](radial.md) gives $\langle T,G T\rangle\le\tau_m(T^\dagger e^{\delta W}T e^{\delta W})$ on the invariant space. Choose $T=e^{-2\delta W}$ in [the variational formula](fold.md); $T$ is invariant, and the denominator is at most $\tau_m(T)$. Hence
$$
 F_m(a^2)\ge\tau_m(e^{-2a^2 W})
 = E_1\exp[-a^2\textstyle\sum_{j=1}^m r_j^2/2].
$$
Here $r$ is the positive integer chain of [radial.md](radial.md). This estimate does not presume that a typical path can be cut off at negligible relative cost.

Let $P$ be its one-step transition operator and $D$ multiplication by $\exp(-a^2r^2/2)$. The last expression equals $[(PD)^m\mathbf1](1)$. We prove a pointwise subsolution for every fixed $\epsilon\in(0,1)$ and all sufficiently small $a>0$:
$$
 f(r)=(e^{-ar^2/2}-b)_+,\qquad
 PD f\ge (1-(3/2+\epsilon)a)f
$$
for a constant $b\in(0,1)$ depending just on $\epsilon$.

Write $x=\sqrt a r$, $g=e^{-x^2/2}$. On any fixed bounded $x$ interval, uniformly for integers $r\ge1$, one has
$$
 PDg/g=1-3a/2+O(a^2),\qquad PD\mathbf1=1-a x^2/2+O(a^2).
$$
For the first identity put $c=a+a^2$; the exact ratio is
$e^{-a^2r^2/2-c/2}(\cosh(cr)-\sinh(cr)/r)$.
For the second use $c=a^2$ with the same expression. Both expansions follow by series, including $r=1$.

By positivity $PD f\ge PDg-bPD\mathbf1$. Where $g>b$, subtracting the target lower bound gives at least
$$
 a\big[\epsilon g+b(x^2/2-3/2-\epsilon)\big]+O_b(a^2).
$$
For $x^2/2\ge3$ the bracket is at least $\epsilon b$. Otherwise choose $b<\epsilon e^{-3}/5$ so that the bracket exceeds $\epsilon e^{-3}/2$. Since $g>b$ implies bounded $x$, this proves the subsolution; elsewhere nonnegativity suffices. Iteration gives
$F_m\ge (1-(3/2+\epsilon)a)^m f(1)$.
The prefactor is bounded away from zero as $a\downarrow0$. Divide negative logs by $ma$, then let $\epsilon\downarrow0$.
