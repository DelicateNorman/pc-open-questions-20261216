# An obstruction independent of the coding

We prove that the rate in [the partial theorem](stages.md) cannot be
improved for its constructed law. This says nothing about a different
law satisfying [the question](statement.md).

## Test with two row segments

On a length-$n$ segment $I$ write $Z_I$ for the fraction of minus
spins. For two segments at distance greater than $2r$ and a function
$g:[0,1]\to[0,1]$ with Lipschitz constant $D$, every radius-$r$ block
prediction with error $\delta$ per site obeys
$$
 |\mathrm{Cov}(g(Z_I),g(Z_J))|\le 4D\delta .
$$
Indeed the predictions on the two segments are independent. On each
segment the expected change in the minus fraction in absolute value
is at most $\delta$. Both the expectation of the product and the
product of expectations change by at most $2D\delta$. This proof uses
only a coupling to independent predictions, so changing the underlying
independent labels cannot evade the bound.

## Application to the constructed law

Take an odd stage $i$ and use its $k,L,m,H$. Take
$n=L/4$, $r=L/8$ and the segments of row zero with horizontal
coordinates $[0,n-1]$ and $[2n,3n-1]$. Write
$$
 u=k/(9\sqrt L),\quad v=m/(9\sqrt H).
$$
The [tile estimates](tiles.md) give a shared event of probability
at least $u$ on which both segments are entirely in $G_L$. The
one-site probability for $G_H$ is at least $v$ and at most $2700v$;
also the one-site probability for $G_L^{+b}$ is at most $2700u$.
For the explicit constants, at any size $L$ with $k\ge 32$ the strip
sum in the tile proof is at most
$$
 2/\sqrt L+\frac{32\sum_n w_n+8(k+1)(1+\sqrt L)}{L}
 \ \le\ 300k/\sqrt L
$$
since $\sum_n w_n\le8k\sqrt L$. A strip bound above one is harmless;
if a retained square is empty use the full tile instead.

Let the previous configuration have minus density $\mu\le1/4$
(choose the first scale accordingly), and let $P_0=L_{i-1}\le H$
for all sufficiently late stages. Write $\rho$ for an upper bound
on per-site changes due to stages after $i$.
Consider $g(z)=\min(1,\max(0,4(z-\mu)/v))$.

Before the stage, the variance of either row fraction is at most
$V_0=(24P_0+1)/n$, since the labels within radius $6P_0$ suffice.
For the hypothetical configuration obtained by forcing minus on
**all** of $G_H$, the variance is at most $V_1=(24H+1)/n$:
it uses labels within radius $6H$. These follow by summing at most
one per possibly dependent ordered pair. The hypothetical mean is
$\mu+(1-\mu)\Pr(0\in G_H)\ge\mu+3v/4$. This configuration is
independent of the shared event, and on that event it agrees on
both segments with the actual stage output. By Chebyshev and a union
bound, both tests equal one with conditional probability at least
$1-8V_1/v^2$. Subsequent changes can decrease the product expectation
by at most $8\rho/v$.

Unconditionally each test has expectation at most
$B=4(\sqrt{V_0}+2700^2 uv+\rho)/v$ by its Lipschitz bound,
Cauchy–Schwarz and independence of the two masks. Combining gives
$$
 \delta\ \ge\ \frac v{16}
 \left[u(1-8V_1/v^2)-8\rho/v-B^2\right].
$$
In the construction $\rho$ decreases faster than every power of $L$
along these stages. Since $H=L^{a+o(1)}$, $P_0=L^{o(1)}$ and
$a<1/2$, we have $V_1/v^2=L^{2a-1+o(1)}=o(1)$ and
$V_0/v^2=L^{a-1+o(1)}=o(u)$. Thus $B^2=o(u)$, giving
$\delta\ge uv/32$ eventually. Here $uv$ is comparable to $L^{-s}$,
as claimed. The proof of this lower bound is entirely about the
initial field; it uses no mixing-time estimate.
