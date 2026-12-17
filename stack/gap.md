# Uniform gap and all repeated-cell values

Keep the [binary notation](alternation.md). Over **all** finite stacks we obtain
$$
 J\ \ge\ F^2\left(\frac{24}5+
 \frac{\operatorname{dist}(1,2L\mathbb N_0)^2}{600}\right),
 \qquad L=\sqrt{12a}=\sqrt F/2,\quad \mathbb N_0=\{0,1,\ldots\}.       \tag{4}
$$
Equality in $J\ge(24/5)F^2$ requires an equal-width repetition and is then attained. Thus the minimum possible layer count suffices for $F=1/n^2$ for every positive integer $n$. The gap in (4) at other $F$ does not compare extra layers against optimal minimum-count stacks.

## Arc comparison

Write $s=|f'|$. Since $\langle f\rangle=0$, $\langle s^2\rangle=a$ and $\langle f'' f^2\rangle=-2\langle f s^2\rangle$, the integral of
$$
 V(f)+W(f)s^2,\qquad V(y)=4y^2-2\delta ay+\tfrac{24}5a^2,\qquad
 W(y)=2\delta y-\tfrac{48}5a
$$
equals $J/48^2-(24/5)a^2$. Here $\min V\ge91a^2/20$.

Split at all zeros of $f'$ (finitely many since the slopes of $f'$ are $\pm1$). Orient each arc so that $f$ increases from $m$ to $M$ over length $\ell$, starting and ending at rest. Integrating the two bounds $-1\le f''\le1$ against $2f'$ from either end gives
$$
 s(y)\le s_0(y)=\sqrt{2\min(y-m,M-y)} .
$$
The fastest traversal has length $T=\int_m^M dy/s_0=2\sqrt{M-m}\le\ell$. Its first half has height $m+x^2/2$ at time $x$, its second is the reflection about the midpoint in time and height. Set $b=(M+m)/2$ and $t=T^2/12$. Then $M=b+3t/2$. Denoting time averages on this traversal by a subscript 0,
$$
 \langle y\rangle_0=b,\quad \langle(y-b)^2\rangle_0=6t^2/5,\quad
 \langle s_0^2\rangle_0=t,\quad\langle y s_0^2\rangle_0=bt,\quad
 \langle(y-b)_+s_0^2\rangle_0=3t^2/10 .
$$
Indeed with $H=T/2$ one averages $x^2$ for the squared speed and $(H^2-x^2)^2/4$ for the variance over $[0,H]$. For the last identity integrate $(H^2-x^2)x^2/2$ on $[0,H]$ and divide by $2H$.

The average integrand at this speed is
$$
 D=4b^2+2\delta b(t-a)+\tfrac{24}5(t-a)^2
 \ \ge\ 3b^2+\tfrac{19}5(t-a)^2.
$$
For the actual arc change variables from time to height. In $V/s+Ws$, replacing $1/s$ by $1/s_0$ leaves a surplus of at least $\min V\cdot(\ell-T)$ after integration. Replacing $s$ by $s_0$ in the other term can cost at most $TR$ where
$$
 R=\frac1T\int_m^M W_+(y)s_0(y)\,dy
 =\langle W_+(y)s_0^2\rangle_0
 \le 2\delta t(b-24a/(5\delta))_++\tfrac35\delta t^2 .
$$
Here $z_+=\max(z,0)$. All integrals at the endpoints are interpreted by limits; $1/s$ integrates to the finite length $\ell$.

In all cases $D-R\ge(t-a)^2/60$:

* If $M\le24a/(5\delta)$ then $R=0$.
* If $t\ge2a$, use $3b^2-2|b|t\ge-t^2/3$ and $(t-a)^2\ge t^2/4$. This leaves at least $(19/20-1/3-3/5)t^2=t^2/60\ge(t-a)^2/60$.
* Otherwise $M>24a/(5\delta)$ and $t<2a$, so $b>9a/5>9t/10$. Thus $3b^2-2bt-3t^2/5>3t^2/100$, leaving the entire $19(t-a)^2/5$ term.

Summing over arcs yields
$$
 J\ge F^2(24/5+Z/60),\qquad
 Z=1-\sum T+\sum T((T/L)^2-1)^2 .
$$
For $Z=0$ every arc must have $\ell=T=L$ and attain the fastest speed throughout by continuity. Equality in the weaker bound also forces $D=4b^2=0$ on each arc. There are an even number of arcs since the fastest ones change direction at successive extrema. Each has a single material switch halfway along, and the adjacent half arcs at an extremum have the same material. This gives exactly equal widths. Conversely for $2n$ such widths, repeating the bilayer scales $f$ by $n^{-2}$ with argument multiplied by $n$, giving $F=1/n^2$ and $J=24/(5n^4)$.

## Quantitative separation

Let $j$ count the arcs with $T\ge L/2$. The sum of the smaller $T$ is bounded by $16/9$ times their contribution to the squared-error sum in $Z$. For each larger $T$, with $r=T/L$,
$$
 |T-L|=\frac{T|r^2-1|}{r(r+1)}\le\tfrac43 T|r^2-1| .
$$
Cauchy–Schwarz and $\sum T\le1$ give $|1-jL|\le(16/9)Z+(4/3)\sqrt Z$. This bounds the distance in (4) if $j$ is even.

If $j$ is odd, assign $\epsilon=1$ to each originally increasing arc and $-1$ to each originally decreasing arc. Periodicity gives $\sum\epsilon T^2=0$ since the height change has magnitude $T^2/4$. The signed count of the large arcs is an odd integer, so
$$
 L\le\left|\sum_{T\ge L/2}\epsilon L\right|
 \le\sum_{T\ge L/2}\frac{|T^2-L^2|}L+\sum_{T<L/2}\frac{T^2}L
 \le 2\sqrt Z+\tfrac89 Z .
$$
Indeed each large summand is at most $2T|r^2-1|$, and each small one at most $T/2$. The nearest multiple of $2L$ is at distance at most $L$ from one.

For $Z\le1$ both parity bounds are at most $(28/9)\sqrt Z$; for $Z>1$ the distance in (4) is at most one. Thus $\operatorname{dist}(1,2L\mathbb N_0)^2\le10Z$, proving (4).
