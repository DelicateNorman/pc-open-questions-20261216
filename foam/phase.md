# Phase diagram and transition width

Use the notation of [the connected estimate](connected.md); set $D_0=M_0=1$.
Write $z=c n^{2/3}$, $n$ even. All bounds below are uniform for $c$ in any fixed compact subinterval of $(0,\infty)$ unless otherwise specified. The normalized partition function is $M_n(z)/D_n$. We show
$$
 \frac1n\log \frac{M_n(z)}{D_n}
 =\max_{0\le x\le1} f_c(x)+O(n^{-1/6}),\qquad
 f_c(x)= x+\frac12\left[(1-x)\log(1-x)-x\log x+x\log(c^3/9)\right].
 \tag{1}
$$
Use $0\log 0=0$. The variable $x$ is a fraction of triangles, not a fraction of components.

## Component estimates

A connected gluing of $r$ triangles has at most $r/2+2$ vertices: its Euler characteristic is $F-r/2\le2$. The corner links are cycles by the endpoint pairing description; the bound applies to loops, self-pairings and nonorientable surfaces too. The two-triangle polynomial is
$C_2(z)=42z+54z^2+24z^3$ by the recurrence in the README. Its cubic term represents spheres.

Call components with $4\le r<\delta n$ small, keeping pairs separate, and those with $r\ge\delta n$ large. For any fixed $H>0$, choosing $\delta>0$ sufficiently small gives
$$
 \sum_{4\le r<\delta n}\frac{C_r(z)}{r!}(H/\sqrt n)^r=O_H(n^{2/3}).
 \tag{2}
$$
Only even sizes occur. Indeed compare at $c r^{2/3}$ by the degree bound and (1) of the connected estimate:
$$
 C_r(z)\le D_r e^{O(r)}(n/r)^{r/3+4/3}.
$$
By Stirling each summand in (2) is bounded by $(KH)^r(r/n)^{r/6-4/3}$. Treat $4,6,8$ separately; for $r\ge10$ the exponent is at least $r/30$, so a geometric bound works. This step allows $H$ arbitrarily large if fixed before the cutoff.

For $m$ even, $0\le m\le n$, let
$$
 A_m=\frac{(C_2(z)/2)^{m/2}}{(m/2)!},
 \qquad
 B_m=[t^m]\exp\left(C_2(z)t^2/2+
 \sum_{4\le r<\delta n}C_r(z)t^r/r!\right).
$$
Then $A_m\le B_m\le A_m e^{O(n^{2/3})}$:
$A_{m-s}/A_m\le(m/C_2(z))^{s/2}\le(H_0/\sqrt n)^s$
for some constant $H_0$ and even $0\le s\le m$. Apply (2) after expanding the exponential. Moreover for any fixed $a>1$ we can use $H=aH_0$ and bound the terms with at least $\epsilon n$ triangles in small components by $A_m a^{-\epsilon n}e^{O(n^{2/3})}$, for every fixed $\epsilon>0$. Among the remaining pairs, the number of nonspheres has binomial law with failure probability $O(n^{-2/3})$ conditional on their number, so a positive fraction of $n$ such failures is also exponentially suppressed.

## Macroscopic sizes

For a multiset of large sizes $r_1,\ldots,r_j$, put $m=n-\sum_i r_i$, $x=m/n$, $y_i=r_i/n$. If $k_r$ is the multiplicity of size $r$, the contribution divided by $D_n$ is exactly
$$
 \frac{n!}{D_n} B_m\prod_i\frac{C_{r_i}(z)}{r_i!}\prod_r\frac{1}{k_r!}.
$$
The connected estimate applies with $B$ enlarged by $\delta^{-2/3}$. Since $j\le1/\delta$, Stirling and the bounds on $B_m$ give its logarithm divided by $n$ as
$$
 x+\frac12\left[\sum_i y_i\log y_i-x\log x+x\log(c^3/9)\right]+O_\delta(n^{-1/6}).
 \tag{3}
$$
For clarity, $\log D_r=(3r/2)(\log(6r)-1)+O(1)$ and $C_2(z)/2=12c^3 n^2(1+O(n^{-2/3}))$. There are polynomially many such lists. Splitting a positive mass strictly decreases $\sum y_i\log y_i$, so (3) gives the upper bound in (1). For the lower bound take all pairs, or a single large component and pairs, rounding to even sizes; the interior maximizer when present has $1-x\ge1/2$, so any sufficiently small cutoff works. In the all-pair case the error in the log divided by $n$ is just $O(n^{-1/3})$, also when including small components.

## The two phases

Since $f_c'(x)=\frac12\log(c^3/(9x(1-x)))$, the competing maxima are the endpoint $1$ and, when $c^3<9/4$, the smaller stationary point $x(c)$. At this point
$$
 f_c(x(c))-f_c(1)=x(c)-1-\tfrac12\log x(c).
$$
Let $x_*$ be the unique root of $\log x=2(x-1)$ in $(0,1/2)$ and put $c_*=[9x_*(1-x_*)]^{1/3}$. Below $c_*$ the interior point wins; above, the endpoint wins. At $c_*$ they tie.

It follows that for fixed $c<c_*$ there is with high probability one component of size $(1-x(c)+o(1))n$ and a fraction $x(c)+o(1)$ of all triangles in two-triangle spheres. For $c>c_*$ the latter fraction tends to 1. Indeed for fixed sufficiently small $\delta$, compactness in (3) gives an exponential gap outside any fixed neighborhoods of the maximizing lists. Equation (2) and the pair tail bound exclude a positive fraction in the other small pieces. For a large component the contribution with $F\ge\epsilon n$ is at most $2^{-\epsilon n} C_{r_i}(2z)$, negligible by both sides of the connected estimate. Consequently $F/n$ tends to $3x(c)/2$ or $3/2$ respectively. These concentration statements are in probability.

## Equal weight and width

Let $L_n(c)$ and $U_n(c)$ be contributions to $M_n(z)/D_n$ from $F<n$ and $F\ge n$, respectively. The ratio $U_n/L_n$ is continuous strictly increasing from zero to infinity since both supports are nonempty (one may use pairs with one or three vertices). Thus the equal-weight parameter $c_n$ exists, is unique and tends to $c_*$. In a fixed sufficiently small neighborhood of $c_*$,
$$
 \log U_n(c)=n f_c(1)+O(n^{2/3}),\qquad
 \log L_n(c)=n f_c(x(c))+O(n^{5/6}).
 \tag{4}
$$
To see the separation, choose a small fixed $\delta$ as in (2) with $a=2$. Near the interior maximum $x<1/3$, even Euler's bound gives $F\le n/2+m+2j<n$ for large $n$. On the no-large list ($x=1$) the wrong side requires a positive fraction of triangles outside sphere pairs. All lists with $j\ge1$ outside a fixed small neighborhood of the unique one-large maximizing list at $c_*$ are separated from **both** maxima by a fixed gap, by compactness at $c_*$ and continuity after shrinking the parameter neighborhood. The same continuity argument applies to the exponential penalty for the wrong side on the no-large list. The lower bounds in (4) follow by the two explicit choices of lists in (1), using sphere pairs. In particular at any $c\to c_*$, conditionally on the lower and upper events, $F/n$ converges in probability to $3x_*/2$ and $3/2$ respectively, by the same estimates with arbitrarily small fixed neighborhoods.

Write $g=3(1-x_*)/2$. At $c_n e^{s/n}$ with fixed real $s$, the two conditional ensembles at $c_n$ are reweighted by the bounded continuous function $\exp(sF/n)$ of $F/n\in[0,3/2]$. Hence
$$
 P_{c_n e^{s/n}}(F\ge n)\longrightarrow \frac{1}{1+e^{-gs}}.
$$
This gives the width in log fugacity. It does not locate the center to that precision. See [the displacement bound](shift.md).
