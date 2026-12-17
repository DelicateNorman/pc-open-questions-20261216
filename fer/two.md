# A strict improvement from two consecutive steps

**Partial result for review.** In the notation of [the problem](statement.md) and [step.md](step.md), if $K_1\le\rho+4\cdot10^{-8}$ then $K_3<\rho$. Thus the Fer product converges uniformly on the time interval for all such drives. We do not determine the exact radius. All terminating decimals below are exact constants.

The point is that near equality in the first step forces the new velocity to turn, while near equality in the second forces it to stay almost parallel to one fixed direction on the same interval. The comparison is in mean square, without bounding the rate of change of the drive.

## Consequences of near equality

Let $\epsilon=4\cdot10^{-8}$ and suppose $K_1\le\rho+\epsilon$ but $K_3\ge\rho$. Then $K_2\ge\rho$ by the one-step bound. Use subscripts 1 and 2 for the maximal weights $M_j$ and defects $D_j$ in [(1)](step.md). Since $M_j\rho-I(M_j)\le\rho$,
$$
 0\le K_2-\rho\le M_1\epsilon,\qquad
 D_1/M_1\le\epsilon,\qquad D_2/M_2\le M_1\epsilon .
$$
The weights are positive since outputs are positive. In fact both are greater than 1: for $M\le1$ the output is at most $M(\rho+1.5\epsilon)-\pi M^2/4$, increasing on this interval and less than $\rho$ even at 1. Accordingly each of the two $L^2$ norms of $P-Q$ up to the respective first visit is at most
$$
 \sqrt{3\epsilon}<\delta:=.00035 .
$$

Use first-input arc length $s$. Denote the first primitive by $rn$ and keep the notation $w$ from step one. The second input is the first output $k=vu$ with speed $v=\eta(r)w$ and direction $u$ where $v>0$. Write $V(s)=\int_0^s v$. Take $a=.1,\ b=.4$. The entire interval $[0,b]$ precedes the first visit since $\tau_1>1$.

For $a\le s\le b$,
$$
 s\ge r(s)\ge s-\frac{s^3}{3\cdot1.9}-\delta\sqrt{s}>.97s .
$$
Indeed the radial target is at least $\sqrt{1-s^2}\ge1-s^2/1.9$ on $[0,b]$ from $\eta(r)/M_1\le s$; integrate and apply Cauchy–Schwarz. The other component of the defect gives, for $0\le l<t\le b$,
$$
 \left|V(t)-V(l)-\int_l^t\eta(r(s))^2/M_1\,ds\right|
 \le\delta\sqrt{(t^3-l^3)/3}.
$$
Use $\eta\le s$ for the upper bound and $\eta>.98r$ on $[a,b]$ for the lower bound. With $V=V(b)$ and $W=V(b)-V(a)$ this yields
$$
 V(s)\le s^3/3+\delta\sqrt{s^3/3},\quad
 V<.022,\quad V(a)<.00035,\quad V<1.03 W,
$$
$$
 W\ge\frac{(.98\cdot.97)^2}{1.5}\frac{b^3-a^3}{3}
       -\delta\sqrt{(b^3-a^3)/3}>.0125 .
$$
Here the ratio bound uses the lower bound on $W$.

## Second step: a nearly straight segment

Use second-input arc length $y=V(s)$ and let $R(y)$ be the length of the second primitive (its distance from the origin). The interval $[0,V]$ lies before $\tau_2>1$. Choose $e$ along the second primitive at $V$ (an arbitrary unit vector if it vanishes). Then
$$
 \int_0^b v|u-e|^2\,ds=2(V-R(V))
 =\int_0^V |P_2-(1,0)|^2\,dy .
$$
The first equality expands the square, and the second uses $\int R'=R(V)$. No local choice of the direction of this primitive is necessary.

The second component $z$ of $Q_2$ is at most $R(y)\le y\le.022$. Hence
$$
 |Q_2-(1,0)|^2=\frac{2z^2}{1+\sqrt{1-z^2}}
 \le\frac{2y^2}{1+.999}.
$$
The triangle inequality in $L^2$ now gives
$$
 \left(\int_0^b v|u-e|^2\,ds\right)^{1/2}
 \le\delta+.58 V^{3/2}. \tag{2}
$$

## First step: a forced direction change

On $[a,b]$ the first radial direction $n$ is absolutely continuous. Where $v>0$,
$$
 n\cdot u=0,\quad n'=p/r,\quad
 n'\cdot u=\frac{B(r)}{\eta(r) r} w\le-1.24 w
$$
by the signed component of the Pauli map and $\eta(r)\le r$. The sign, lost in the one-step norm inequality, is essential.

Set $z(s)=V(s)-V(a)$ and $\phi(s)=z(s)(1-z(s)/W)$. This vanishes at both endpoints. On the set $v=0$ we also have $w=n'=\phi'=0$ almost everywhere because $\eta(r)>0$ there on this window. Values of $u$ there do not matter. With $g=\phi n$, integrate $g'\cdot e$ to zero to obtain
$$
 \left|\int_a^b g'\cdot(u-e)\,ds\right|
 \ge 1.24\int_a^b\phi w\,ds
 \ge \frac{1.24}{b}\int_a^b\phi v\,ds=\frac{1.24\,W^2}{6b}.
$$
To apply weighted Cauchy–Schwarz, note that $\phi\le V(s)$ and
$$
 \frac{\phi}{\eta(r)r}
 \le\frac{b/3+\delta/\sqrt{3a}}{.98\cdot.97^2}<.15 .
$$

Since $n'\perp n$ and $\phi'=v(1-2z/W)$,
$$
 \int_{\{v>0\}\cap[a,b]}\frac{|g'|^2}{v}\,ds
 =\int_a^b v\left[(1-2z/W)^2+\left(\frac{\phi}{\eta(r)r}\right)^2\right]ds
 \le W(1/3+.15^2).
$$
Thus the left side of (2) is at least
$$
 \frac{1.24\,W^{3/2}}{6b\sqrt{1/3+.15^2}}>.86 W^{3/2}.
$$
Consequently $\delta>(.86-.58\cdot1.03^{3/2})W^{3/2}>.253\cdot.0125^{3/2}>\delta$, impossible. The [rational checks](verify.py) verify the numerical comparisons.

This proves $K_3<\rho$. Applying the one-step bound to the remaining inputs gives $K_j\to0$. At each finite stage factoring out the next exponential gives the stated recursion by the derivative formula for a matrix exponential. The remaining propagator is unitary and its distance from identity on the whole interval is at most the integral of its generator norm, by the integral equation. Hence the products converge uniformly to the exact propagator.
