# Enclosing the old scale without finding the minimizer

This numerical appendix is separate from the analytic improvement. It uses [radius.py](radius.py) with Arb/Acb ball arithmetic. Notation follows [step.md](step.md).

## Global comparison

On the increasing branch the weight $\eta$ is strictly concave, as certified below. Let $x(u)$ be its inverse there. For $0<M<M_*$,
$$
 L(M)=I'(M)=\int_0^{x(M)}\frac{M\,dr}{\sqrt{M^2-\eta(r)^2}}
 =M\int_0^1\frac{x'(Ms)}{\sqrt{1-s^2}}\,ds .
$$
For instance, substitute $u=\eta(r)$ and write $\sqrt{M^2-u^2}=\int_u^M v/\sqrt{v^2-u^2}\,dv$; Tonelli and continuity of the resulting inner integral give the formula. Since $x'$ is positive and increasing, $I$ is convex, extending continuously to both endpoints. Take $x=1.987119331163$, $m=\eta(x)$. The script verifies that $x$ lies before the first maximum and
$$
 6.210593495582<L(m)<I(m)/(m-1)<6.210593495584 .
$$
The tangent inequality $I(M)\ge I(m)+L(m)(M-m)>L(m)(M-1)$ for $M>1$ gives the lower bound on $\rho$; testing $m$ gives the upper bound. In particular the [two-step guarantee](two.md) covers input length $6.210593535582$. The difference is with the exact scale, not the rounded number $6.2106$.

## Series and interval checks

Put $y=r^2$ and write $\eta(r)^2=yP(y)$. Expanding the trigonometric formula gives
$$
 P(y)=\sum_{k\ge1} c_k y^{k-1},\qquad
 c_k=\frac{(-1)^{k+1}2^{2k+1}(2k+1)}{(2k+2)!}.
$$
On $0\le y\le5$, truncate after $k=24$. For $P,P',P''$ the tail is bounded by $\sum_{k\ge25} k^2|c_k|5^{k-1}<10^{-29}$ by the first term times two (successive ratios are below $1/2$ by the formula). The same bound works with an extra geometric sum of at most $k$ in place of the factor $k^2$ when bounding the divided difference below.

For $r>0$, $f=\eta^2$ satisfies
$$
 2ff''-(f')^2=4y^2\left(3PP'+2yPP''-y(P')^2\right).
$$
The script verifies $P>0$ and strict negativity of the parenthesis over 512 cells. This covers the full increasing branch: $\sqrt5\in(\pi/2,\pi)$ and $1+\cot\sqrt5-1/\sqrt5<0$, checked in the script. At $r=x$ it also verifies $P+yP'>0$, so the test point is on that branch.

For both integrals substitute $r=x(1-t^2)$, $0\le t\le1$. With $h=(1-t^2)^2$,
$$
 m^2-\eta(r)^2=x^2 t^2(2-t^2)D(h),\qquad
 D(h)=\sum_{k\ge1} c_k x^{2k-2}(1+h+\cdots+h^{k-1}).
$$
Evaluate the polynomial through $k=24$ with the constant error $10^{-29}$ subtracted or added, and check the lower polynomial is positive on $[0,1]$ over 256 cells. With $Z=\sqrt{(2-t^2)D(h)}$, the integrands on $[0,1]$ become $2x^2 t^2 Z$ for $I$ and $2m/Z$ for $L$. Integrate the bounding functions in the appropriate order, passing Acb's analyticity flag through the square root and rejecting any enclosure touching zero on division. This avoids subtracting nearly equal values of $\eta^2$ near the endpoint. All decisive comparisons use separated balls; the code does not depend on the displayed precision.
