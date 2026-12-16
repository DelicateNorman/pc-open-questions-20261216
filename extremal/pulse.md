# A late pulse with positive gain on every prefix

Use [the threshold notation](threshold.md) and fix $\delta>0$. For a profile on positive auxiliary time set
$$
d_f(t)=2\int_t^\infty [e j_f(s)-(s-t)|f'(s)|^2]\,ds-m^2|f(t)|^2,
\qquad J_f(t)=\int_0^t d_f(u)\,du .
$$
This will be the leading term of $D'$ and its integral. If $f_i(t)=f(t/\sigma_i)$ then $d_{f_i}(t)=d_f(t/\sigma_i)$ and $J_{f_i}(t)=\sigma_i J_f(t/\sigma_i)$.

Write $K=e^2+1/4$, $W=9+8e^2+m^2$. Choose $0<\lambda<e$ with $2e\lambda>K$, possible since $2e^2-K=\delta+m^2>0$. Choose positive integers $A,B$ satisfying
$$
\lambda(e-\lambda)A>\delta+3+2\lambda^2+2K+m^2,\qquad \delta B>4W.
$$
Use $a=2^{-A}$, $L=2^B$. Here and below unmarked logarithms are natural.

## Before truncating

Start with the continuous, piecewise smooth profile
$$
f_\infty(t)=
\begin{cases}
0& t\le a/2,\\
(2t/a-1)t^{-i\lambda}&a/2<t<a,\\
t^{-i\lambda}&a\le t<1,\\
t^{-1/2-i e}&1\le t .
\end{cases}
$$
For $t\ge1$ the current is $e/t^2$ and the derivative energy is $K/t^3$. Consequently $d_\infty(t)=\delta/t$. For $a\le t\le1$, direct integration gives
$$
d_\infty(t)=\delta+2\lambda(e-\lambda)\log(1/t)+(2\lambda^2-K)(1-t)
\ge\delta+(2e\lambda-K)(1-t).
$$
For $0\le t\le a$ the contribution from $[a,1]$ is at least $2\lambda(e-\lambda)\log(1/a)$, and from $[1,\infty)$ at least $-2K$. On the ramp the current is nonnegative and $\int_{a/2}^a s|f'_\infty|^2 ds\le3/2+\lambda^2\log 2$. The mass penalty is at worst $-m^2$. Using $1/2<\log 2<1$, the choice of $A$ makes $d_\infty\ge\delta$ on $[0,1]$.

## Truncate, then smooth

Keep the profile to $L$, multiply by $2-t/L$ on $[L,2L]$, then set it to zero. Denote this compact profile by $f_*$. On the final ramp,
$$
0\le j_*\le e/t^2,\qquad
|f_*'|^2\le(4+e^2)/t^3
$$
because the real amplitude derivative has modulus $(1+t/(2L))t^{-3/2}$. Therefore $|d_*-d_\infty|\le W/L$ up to $L$ (bound both integrals from $L$ on by integrating $e|j|+s|f'|^2$ with the factor two). Also $|d_*|\le W/L$ from $L$ to $2L$ and zero beyond.

Since $L\ge B$, $d_*>\delta/2$ on $[0,1]$. For $1\le t\le L$,
$$
J_*(t)\ge\delta(1+\log t)-Wt/L .
$$
The lower bound is concave, exceeds $\delta/2$ at 1, and exceeds $\delta+W$ at $L$. The maximum loss on $[L,2L]$ is $W$. This proves $J_*>\delta/2$ for every $t\ge1$, even though the instantaneous gain need not stay positive.

The three quantities
$$
\int_0^\infty t|f_*'|^2dt,\qquad e\int_0^\infty|j_*|dt,\qquad m^2\sup |f_*|^2
$$
are bounded respectively by $3/2+(1+A)\lambda^2+4+e^2$, $(1+A)e\lambda+e^2$ and $m^2$. All are strictly below $H=12+(A+5)e^2+m^2$ (a larger $H$ is fine).

Approximate $f_*$ in $H^1$ by a smooth $f$ with support strictly inside $(a/4,4L)$. On this fixed finite interval $H^1$ convergence gives uniform convergence and $L^1$ convergence of the currents and squared derivatives, by Cauchy–Schwarz. Thus $d$ and $J$ converge uniformly, including beyond the support where $J$ is constant. Choose the approximation close enough that the three bounds by $H$ persist and
$$
d_f(t)\ge\delta/4\quad(0\le t\le1),\qquad
J_f(t)\ge(\delta/4)\min(t,1)\quad(t\ge0).
$$
The second inequality for small $t$ uses the first, not uniform convergence of $J$ alone. This is the only pulse lemma needed for [matching](matching.md).
