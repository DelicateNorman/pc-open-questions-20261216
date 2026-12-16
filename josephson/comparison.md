# An upper bound of 857/10000

The starting point is the one-step comparison from Akhmerov [1, App. B.4]. We change the signed density at **five** odd frequencies using the [matrix inequality](matrix.md), and certify a new constant. The comparison does not presume that the real transmissions decrease.

## Modified densities

Set $C=3619/5000$. Use both rows of the following table, in the notation of [matrix.md](matrix.md).

| $i$ | $j$ | $k$ | $l$ | $M$ | $b$ | $\lambda$ |
|---:|---:|---:|---:|---:|---:|---:|
|7|13|7/10|7/10|1/1250|9/14|134456/384625|
|9|17|1/2|1/4|1/4000|32/45|4100625/13754572|

For rapidity $q\ge0$ write $T=\tanh^2 q$. At each positive odd $r$ start with $f_r(q)=T^2-CT$. For each row:

* At $r=1$ **subtract** $\min(M,\lambda(\tanh(q/2)-b)_+^2)$.
* At $r=i$ add $\min(M,kT)$; at $r=j$ add $\min(M,lT)$.

By the trace inequality the modifications have nonnegative total after summing over all frequencies and all channels. It suffices to prove that each sorted channel has nonpositive modified sum.

## Comparison along a channel

Let $r_m=2m+1$ and write $q_m$ for one sorted rapidity on this grid. By [1, Eqs. (114), (125)] for the physical pencil,
$$
q_{m+1}\ge[q_m-\log(r_{m+1}/r_m)]_+ .
$$
Endpoint transmissions zero are allowed, and both copies of each nonzero transmission can be used. The first moment is summable: $S(r)=Q+O(1/r)$, $A(r)=O(1/r)$, and the graph bound gives $T=O(1/r^2)$ in fixed finite dimension.

For $a\ge1$ put
$$
H_m(a)=\sum_{j\ge m} f_{r_j}([\log(a/r_j)]_+).
$$
Only finitely many terms contribute. Below we verify that $F=H_0\le0$ and $G=aH_1'(a)\le0$ wherever differentiable. All $H_m$ are continuous and piecewise smooth on compact intervals.

Every $H_m$ with $m\ge1$ is then nonincreasing. Indeed, on the active nodes $r<a$ write $u=(a^2-r^2)/(a^2+r^2)$. Then $\tanh q=u$, $T=u^2$ along the comparison. The sign of the term's log derivative for $r>1$ is the sign of $2T-C$ unless a positive correction with coefficient $k$ or $l$ is unsaturated. In that region $2T-C+k<0$ since $2M/k<C-k$, and likewise for $l$. Positive derivatives therefore precede all negative ones as $r$ increases. Dropping an initial segment from the sum for $G$ cannot make it positive.

Set $a_m=r_m\exp(q_m)$; the speed inequality gives $a_{m+1}\ge a_m$. Thus
$$
f_{r_m}(q_m)=H_m(a_m)-H_{m+1}(a_m)
\le H_m(a_m)-H_{m+1}(a_{m+1}) .
$$
For large $m$, $|H_m(a_m)|\le (1+C)\sum_{j\ge m}\tanh^2 q_j$ by iteration of the speed inequality and the absence of further corrections. The bound tends to zero. Telescoping proves the desired sign. Hence the physical ratio satisfies $M_2/M_1\le3619/5000$ and $\alpha_r\le857/10000$.

## Continuous checks common to both certificates

Write $P(u)=u^4-Cu^2$, $\mathcal D=(1-u^2)\partial_u$. The unmodified contributions to $F$ and $G$ are $P$ and $\mathcal DP$ respectively (omit $r=1$ for $G$). Set $u=0$ for $a\le r$. For $1\le a\le3$ the only possible $T$ is at most $16/25<C$. For $a\le6$ every term in $G$ has $T\le9/25<C/2$. Beyond this, partition at the odd integers.

On a subinterval $[A,B]$ of one such cell, add to the upper bound for $F$ all positive corrections evaluated at $B$ and subtract both head penalties evaluated at $A$; here $\tanh(\log(a)/2)=(a-1)/(a+1)$. For $G$, add $2k u(B)$ at a priced node unless already strictly saturated at $A$, using $dT/d\log a=2u(1-u^2)$; likewise for $l$. These are safe through all changes of formula, with no smoothness assumption at a cap.

## Certificate 1: rational chords and midpoint errors

[verify.py](verify.py) uses the following bounds.

* On an odd cell with $n$ possibly active terms, a single base summand $p(u)$ has second derivative in $a$ equal to $(\mathcal D^2-\mathcal D)p/a^2$. For $p=P,\mathcal DP$ the numerator has absolute value at most 4 and 16, respectively, by converting to Bernstein coefficients on $[0,1]$. In degree $d$, the coefficient of index $i$ of a monomial $u^j$ is $\binom ij/\binom dj$ (zero for $i<j$), and the basis is nonnegative with sum one. Use the larger endpoint value of the **sum** plus $n(B-A)^2/(8A^2)$ times the corresponding bound, by linear interpolation with remainder. Each rational node contribution is rounded **up** to a multiple of $10^{-14}$. Endpoints at activation have zero value. The code bisects until these estimates, with the corrections above, certify every required sign, or fails.
* For the remaining $a\ge701$, put $u(z)=(1-z^2)/(1+z^2)$ on $[0,1]$, and extend $p(u(z))$ by zero for $z>1$. The odd nodes are midpoints with spacing $d=2/a$. For both base functions the integral equals
$$
I=\left(\frac{32-9\pi}{12}\right)-C(2-\pi/2)
 =9143/7500-3881\pi/10000<-1/5500 .
$$
Indeed, integrating $u^4$ and $u^2$ gives the two constants (substitute $z=\tan t$), and $\mathcal DP=-z\,dP/dz$ gives the same integral by parts. The code bounds $\pi$ below by Machin's formula with alternating remainders.

For the zero extension the variation of the first derivative is at most $5\|p'\|_\infty+2\|p''\|_\infty<144$. Indeed $|u'|\le2$, $u'$ changes monotonicity once so has variation at most 4, and the jump at 1 costs at most $\|p'\|_\infty$. The code checks the polynomial bounds by Bernstein coefficients. A midpoint sum differs from $I/d$ by at most $d/8$ times this variation: on each cell the integration error kernel against the second derivative measure is at most half the squared distance to the nearer endpoint, before dividing by $d$. Hence an upper bound, even adding **all** positive caps, is
$$
-a/11000+144/(4a)+2(1/1250+1/4000)<0.
$$
For $G$ the price derivatives vanish at these scales, and the omitted $r=1$ base derivative is positive.

## Certificate 2: polynomial signs and Bernoulli remainders

[polynomial.py](polynomial.py) does not load the first checker. For each interval write $a=(L+Rx)/(d(1+x))$, $0\le x\le\infty$, with integer $L,R,d$. Construct $P(u(a))$ directly over a positive denominator and differentiate the quotient by applying $a\partial_a=(L+Rx)(1+x)\partial_x/(R-L)$. Sum fractions by a balanced product tree. Add the correction bounds; all coefficients of each required numerator are strictly negative and the leading degree matches the denominator. Otherwise subdivide or fail. This covers $3\le a\le91$.

For $a\ge91$ and either base function $f(z)=p(u(z))$ on $[0,1]$, use a sharper estimate for the full midpoint sum with $d=2/a$:
$$
\left|\sum_{j\ge0}f((j+1/2)d)-I/d\right|
\le \frac d{12}|f'(1)|+\frac{d^2}{48}
\left(|f''(1)|+\int_0^1 |f'''(t)|\,dt\right)
$$
where the sum uses zero beyond 1. To see this, integrate $f'$ against the periodic first Bernoulli polynomial at $t/d+1/2$; this gives the difference by its unit downward jumps and $f(1)=0$. Integrate by parts twice, using $f'(0)=0$, $B_3(1/2)=0$, $|B_2|\le1/6$, $|B_3|\le1/8$. The checker includes the endpoint at 1 even when it is not a midpoint. Arb series on 512 closed cells certify $|f'(1)|<2$ and the bracket below 180, by enclosing the Taylor coefficient of order three over each cell and multiplying by six. Adding all positive caps still gives a negative bound at 91, decreasing thereafter. Again the $r=1$ term omitted in $G$ is positive, and all added prices are saturated.
