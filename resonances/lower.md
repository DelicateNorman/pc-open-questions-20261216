# Lower bound: continuing just below the frequency interval

Use (2) of the [gap identity](gap.md) with $e=\max|F|-d$ sufficiently small. We prove
$$
 \log(1/e)\le C(1+Ne).
$$
All constants are absolute. This implies $e\ge c\log N/N$ for large $N$: if $e<N^{-1/2}$ use $\log(1/e)>(\log N)/2$ and otherwise the bound is automatic. The estimate holds for every sum, so taking an infimum is legitimate.

## A mismatch below the axis

In the lower half-plane the following function agrees on $(1,2)$ with the **upper** boundary values of the ideal solution:
$$
 L(w)=\frac{5w^2-8-4Q(w^2)}{9w^2}=\frac{d^2}{f(w^2)} .
$$
Indeed $w^2$ approaches the lower side for positive real $w$ approached from below. The formula is analytic and bounded there, extends continuously to the axis (removable at zero), and tends to $1/9$ at infinity. For $x\in J=[5/4,7/4]$ and all sufficiently small $y>0$, $\operatorname{Im} L(x-iy)\ge 2b$ with $b>0$ fixed.

At $w=x-iy$ an oscillator contributes imaginary part
$$
 \frac{A x(\gamma-2y)}
 {(t-x^2+y^2-\gamma y)^2+x^2(\gamma-2y)^2}.
$$
Omit isolated poles in line integrals. Only $\gamma>2y$ can contribute positively. For $t,\gamma\le10$ each such term integrates over $J$ to at most $C A$, by the substitution $u=x^2$ and comparison to a Cauchy kernel of width $\gamma-2y$. By (2) their summed strengths are at most $Ce/y$. For $t>10$ or $\gamma>10$ the denominator is bounded below by $c((1+t)^2+\gamma^2)$ for $0<y<1/10$: when $\gamma\ge t$ the imaginary square suffices, and otherwise $t>10$ and the real square controls $t^2$. Thus the other positive terms integrate to at most $Ce$. Choose $y=Ke$ with a **fixed** sufficiently large $K$ and then $e$ small. Markov's inequality gives a measurable set $S\subset J$, $|S|\ge |J|/2$, where
$$
 |D(x-iy)|\ge b,\qquad D=F-L .
$$
Indeed on this set the positive contributions total at most $b$. No separation between poles or uniform lower bound on their imaginary parts was assumed.

## Cost of continuing a small error

For every oscillator include both lower half-plane roots $p$ of $t-w^2-i\gamma w$ with multiplicity, even for critical damping or common roots. Form
$$
 B(w)=\prod_p\frac{w-p}{w-\overline p}.
$$
The product $BD$ is bounded analytic in the lower half-plane for each fixed design, continuous to its boundary including infinity. The Poisson inequality for the subharmonic log modulus gives
$$
 \log|D(x-iy)| \le
 \int_{\mathbb R} P_y(x-u)\log|D(u)|\,du+\log(1/|B(x-iy)|),
 \quad P_y(v)=\frac{y}{\pi(v^2+y^2)} .
$$
This follows also by first applying the disk maximum principle after a half-plane map to the truncated subharmonic function $\max(\log|BD|,-M)$, then sending $M$ to infinity. The boundary modulus of $B$ is one. Points exactly at poles may be discarded.

Average over $x$ uniform on $S$.

* For each $p=a-ih$, $h>0$, the integral of the nonnegative log penalty over the whole horizontal line is
$$
 \frac12\int_{\mathbb R}\log\frac{v^2+(y+h)^2}{v^2+(y-h)^2}\,dv
 =2\pi\min(y,h).
$$
This follows by integrating the Cauchy kernel in its width from $|y-h|$ to $y+h$. All poles together cost at most $CNy$ after averaging.

* Off $[1,2]$, $P_y(x-u)\le Cy/(1+u^2)$ for $x\in J$. The weighted integral of $\log^+|D(u)|$ is $O(1+N)$: $L$ is bounded and each strength is at most 2. Bound $|D|$ by an absolute constant times the product over oscillators of $1+2/|(u-p_1)(u-p_2)|$. This factor is bounded by the product of $1+\sqrt2/|u-\operatorname{Re} p_k|$ over the two roots. Their logarithms have uniformly bounded weighted integrals by splitting at distance one. The outside contribution is therefore at most $C(1+N)y$.

* On $[1,2]$ the averaged kernel is bounded above by $1/|S|$ and has mass $\alpha\in[1/2,1]$ for small $y$ since $J$ stays inside. Jensen's inequality and (2) give an upper bound on this part of
$$
 \frac{\alpha}{2}\log\frac{C e}{\alpha |S|}\le\frac14\log e+C'.
$$
The kernel estimate is independent of the location and shape of $S$.

Together these give $\log b\le\frac14\log e+C(1+Ny)$. Substituting $y=Ke$ proves the bound. This argument loses constants in the choice of depth and in the pole penalty; it does not evaluate a leading coefficient.
