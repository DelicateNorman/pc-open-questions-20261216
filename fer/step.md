# A one-step bound with a defect term

References are in the [problem](statement.md). We rederive the weight and bound of Bagnasacco and Giovannetti [1] in a form retaining the loss on an initial segment. The [two-step estimate](two.md) uses that loss. No numerical extremizer is assumed.

## Pauli map

Write $H=h\cdot\sigma$, $f=\int_0^t h$, $r=|f|$, $n=f/r$ when $r>0$. In the Fer step, conjugation by $\exp(i\lambda f\cdot\sigma)$ rotates the vector by $-2\lambda r$ about $n$ (differentiate and use the Pauli commutator). The radial component cancels. Write $p=h-(n\cdot h)n$. The next vector is
$$
 k=B(r)p+A(r)n\times p,\quad
 B(r)=\cos(2r)-\frac{\sin(2r)}{2r},\quad
 A(r)=-\sin(2r)+\frac{1-\cos(2r)}{2r}.
$$
At zero take $k=0$. Then $|k|=\eta(r)|p|$, where
$$
 \eta(r)=|B(r)+i A(r)|=|e^{-ir}-\sin(r)/r|,\qquad\eta(0)=0.
$$
In particular $\eta(r)\le r$: integrate the difference of the two rotations, or use
$$
 B+iA=-2ir\int_0^1 t e^{-2irt}\,dt .
$$
Also $\eta\le3/2$: for $r\ge3/2$ use $\eta^2=1-\sin(2r)/r+\sin^2(r)/r^2\le19/9$. For $0<r\le2/5$ we have
$$
 \eta(r)\ge r(1-r^2/9)>.98r,\qquad -B(r)\ge r^2(4/3-8r^2/15)>1.24r^2.
$$
For the first inequality center the probability density $2t$ on $[0,1]$ at its mean $2/3$, take the real part after removing the mean phase and use $\cos u\ge1-u^2/2$ with variance $1/18$. For the second use $-B=\int_0^1 2rt\sin(2rt)\,dt$ and $\sin u\ge u-u^3/6$ for $u\ge0$.

## The one-step scale

Let $x_*$ be the first maximum of $\eta$, and $M_*=\eta(x_*)$. In fact $\eta$ increases strictly up to $x_*$ and this maximum is global. For $0<x<\pi$ the derivative of $\eta^2$ is
$$
 \frac{2}{x^3}\left[(x\sin x)^2-(\sin x-x\cos x)^2\right].
$$
The second squared quantity has positive base by differentiation. Thus the sign is that of $1+\cot x-1/x$, strictly decreasing from 1 to $-\infty$, with a zero in $(\pi/2,\pi)$. For $x\ge\pi$, $\eta^2\le1+1/\pi+1/\pi^2<\eta^2(3\pi/4)$.

For $0\le M\le M_*$ let $x(M)$ be the first radius with weight $M$. Set
$$
 I(M)=\int_0^{x(M)}\sqrt{M^2-\eta(q)^2}\,dq,\qquad
 \rho=\min_{1<M\le M_*} I(M)/(M-1).
$$
This is [1, Eq. (62)] with $I$ parameterized by weight rather than radius. Continuity follows by continuity of the inverse and of the integrand on its domain. Since $x(M)\ge M$ and $\eta(q)\le q$, $I(M)\ge\pi M^2/4$. Thus the minimum exists, and $\rho\ge\pi$.

## Keeping the directional information

For any input length $\Sigma=\int|h|$ and output length $K=\int|k|$, parameterize $f$ by arc length $s\in[0,\Sigma]$. This is legitimate also for $L^1$ drives: an absolutely continuous curve factors through its cumulative length with a 1-Lipschitz curve of unit speed almost everywhere on the length interval. Indeed chord lengths are bounded by intervening arc lengths, and total variation is preserved. The next vector is linear in the velocity at fixed primitive, so the next primitive and its length transform by the same increasing time change. Intervals of zero input speed add nothing. In unit speed $r=0$ is a null set, since the derivative of an absolutely continuous curve is zero almost everywhere on a level set.

Let $M=\max_s\eta(r(s))$. If $M=0$ then $K=0$. Otherwise let $\tau$ be the first visit to $x(M)$. It exists by continuity and $\tau\ge x(M)\ge M$. For $s\le\tau$ use the two unit vectors
$$
 P=(r',w),\quad w=|p|=\sqrt{1-r'^2},\qquad
 Q=(\sqrt{1-(\eta(r)/M)^2},\eta(r)/M).
$$
Their dot product is $1-|P-Q|^2/2$. Integrating, the term with $r'$ gives $I(M)/M$ by the chain rule even if $r$ backtracks. After $\tau$ bound the output speed by $M$. Thus
$$
 D:=M\Sigma-I(M)-K\ \ge\ \frac M2\int_0^\tau |P-Q|^2\,ds . \tag{1}
$$
In particular the continuous nondecreasing function $\Psi(\Sigma)=\max_{0\le M\le M_*}(M\Sigma-I(M))$ bounds $K$. It satisfies $\Psi(\rho)\le\rho$ and $\Psi(\Sigma)<\Sigma$ for $0<\Sigma<\rho$, including the cases $M=0$ and $M\le1$ by direct comparison. Its iterates therefore tend to zero below $\rho$.
