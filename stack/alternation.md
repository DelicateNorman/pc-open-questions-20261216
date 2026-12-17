# Minimum feasible count and the first interval

Use the [statement](statement.md) and [coefficient identities](coefficients.md). Let $f=v/\delta$, $u=f''$ (light $+1$, heavy $-1$), and define
$$
 a=\langle(f')^2\rangle,\qquad F=48a,\qquad
 J=48^2\langle(4-\delta u)f^2\rangle .
$$
Then $r_1=-\delta^2a$ and $r_2=2\delta^4 a^2-\delta^2J/48^2$. At fixed contrast and $F$ we must **minimize** $J$.

On a layer of length $h$, $f'$ is affine of slope $\pm1$. Its squared integral is at least $h^3/12$, with equality for zero midpoint value. Thus Jensen's inequality on $2m$ layers gives $F\ge1/m^2$. Repeating an equal bilayer $m$ times gives equality: the slopes of $f$ run between $\pm1/(4m)$, with zero mean. The bilayer itself gives $F=1$. Linearly interpolate the width vector of the repeated cell to one with only its first light and first heavy widths nonzero, both $1/2$. The coefficients vary continuously by the layer transfer, so all intermediate $F$ occur. For $N=\lceil F^{-1/2}\rceil$ the feasible $2N$-width vectors form a compact set even with positivity required: a boundary vector of the closed phase simplices would compress to fewer pairs, which is impossible by the lower bound (for $N=1$ both widths are fixed). In particular the best such competitor exists.

## Alternating samples

Draw points independently and uniformly within their specified phases. Given two light draws, let $D$ be the fraction of the heavy phase in the forward arc between them, and let $X=D(1-D)$. Define $Y$ by interchanging phases. Let $E$ be alternation in circular order for two draws of each phase. Its conditional probabilities given the light pair or the heavy pair are $p=2X$ and $q=2Y$, respectively. Set
$$
 \alpha=\tfrac14\Pr(E)=\tfrac12\mathbb E X=\tfrac12\mathbb E Y,\quad
 S=\tfrac12\mathbb E X^2,\quad T=\tfrac12\mathbb E Y^2,\quad
 \beta=\tfrac1{36}\Pr(\text{alternation of three draws of each phase}).
$$
We claim
$$
 F=1-12\alpha,\qquad
 J=\tfrac{24}5-48\alpha-48[(1+\delta)S+(1-\delta)T]+288\beta .       \tag{3}
$$
In particular $F\le1$.

For the derivation, start from a single bilayer. Center a light layer on zero: $f(x)=x^2/2-1/32$ for $|x|\le1/4$, continued by sign reversal after half a cell. Direct integration gives $F=1,J=24/5$. For general layers (1)–(2) give
$$
 c_2=1/12-\delta^2 F/48,\qquad J=8F+2304(c_3-1/360)/\delta^2 .
$$
Iterate the first-order system on $(y,y'/\sqrt\lambda)$ with generator $\sqrt\lambda$ times the matrix with zero diagonal, upper right $1$, lower left $-w$. The trace of an odd product vanishes. At order $(-\lambda)^k$, the integrand over $2k$ ordered points is the sum of the two products of densities, one on odd positions and one on even positions. With $j$ light points this contributes the expected sum in the sorted sample divided by $2^{2k}j!(2k-j)!$: the factor comes from the two phase lengths and the within-phase permutations. Cyclic rotation preserves that sum.

Compare each sum to the bilayer, where the light points are consecutive cyclically. Counts with at most one draw of either phase give no change. Write $l=1-\delta,\ h=1+\delta$.

* For $k=2,j=2$, only alternation changes the sum, from $2lh$ to $l^2+h^2$. Thus $c_2$ increases by $4\delta^2(4\alpha)/64$, giving the first identity.
* For $k=3,j=2$, two lights of the same parity increase the sum by $h(l-h)^2$. This happens for an odd number of heavy draws on the intervening arc, of probability $\mathbb E[4X-8X^2]=8\alpha-16S$. The denominator is $3072$. For $j=4$ interchange phases, replacing $h,S$ by $l,T$.
* For $k=3,j=3$, only alternation changes the sum, by $l^3+h^3-lh(l+h)=8\delta^2$ with probability $36\beta$ and denominator $2304$.

Substitution gives (3). In a finite stack one may compute $\beta$ by choosing three distinct light layers in increasing order, multiplying their three conditional masses by the three intervening heavy-phase fractions (including wraparound), and summing. There are $3!3!$ labelings. In particular $\beta>0$ for $m\ge3$.

## Sharp result for $1/4\le F\le1$

The two conditional probabilities $p,q$ are independent functions of independent pairs, each at most $1/2$. By conditioning and $(1-2p)(1-2q)\ge0$,
$$
 8(S+T)=\mathbb E[{\bf1}_E(p+q)]
 \le \mathbb E[{\bf1}_E(1/2+2pq)]
 \le 2\alpha+2(4\alpha)^2 .
$$
Also $S\le\alpha/4$ since $0\le X\le1/4$. Consequently
$$
 J\ge\tfrac{24}5-48\alpha
 -48[(1-\delta)(\alpha/4+4\alpha^2)+2\delta\alpha/4]+288\beta.
$$
Choose both heavy widths $1/4$, and the light widths $(1\pm\sqrt{(4F-1)/3})/4$ in alternation. If the light phase masses are $z,1-z$, then $X=1/4$ with probability $2z(1-z)$ and is zero otherwise. Also $Y=z(1-z)$ with probability $1/2$ and is zero otherwise. This gives $\alpha=z(1-z)/4=(1-F)/12$, $S=\alpha/4$, $T=4\alpha^2$ and $\beta=0$. Hence the minimum is attained with two pairs, compressing to one at $F=1$. Any three or more pairs are strictly worse. Below $1/4$ the construction fails, and $\beta$ can no longer be dropped without losing sharpness.
