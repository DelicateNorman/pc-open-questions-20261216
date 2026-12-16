# A sharp finite-order threshold for characteristic data

[Question](statement.md) · [Late pulse](pulse.md) · [Matching](matching.md) · [Transverse equations](jets.md) · [Checks](README.md)

**Result proposed for review.** Use the spherical, asymptotically flat Minkowski-to-extremal-Reissner–Nordström *null-data problem* of [1–4 in the question](statement.md). The initial sphere radius is free. Scale the final radius to one, and write $e>0$ and $m\ge0$ for the dimensionless scalar charge and mass (physical couplings times the final radius in geometric units). Take final charge $+1$. Put
$$
\delta=e^2-m^2-\tfrac14 .
$$
At every **fixed finite** order $k\ge0$, there are admissible characteristic data if and only if $\delta>0$. We use the endpoint and transport conditions spelled out [here](jets.md); for order zero take an $H^1$ scalar trace. In the construction the trace can always be chosen smooth with support strictly inside the interval. The transverse derivatives are matched through the prescribed finite order. The choices can depend on all three parameters.

This is a statement about characteristic gluing. It is not a result for all gravitational collapse, a proof of the general Hod–Piran conjecture [5], or an assertion that one profile works for all orders. For the massless necessity direction, Lee [3, Note Added] reports an earlier unchecked argument for $e>1/2$; we do not know its details and make no priority claim. The odd-sphere method below is due to Kehle and Unger [1]; logarithmic phase charging is inspired by Schneider [2].

## Reduced system and the obstruction

Use $V\in[0,1]$ in the gauge $\Omega^2=1$ on the cone with no $dV$ component of the potential. For the complex scalar trace $\phi$, define $j=\operatorname{Im}(\phi\overline{\phi'})$, $w=|\phi|^2$, $p=r'$, $D=-4r\,\partial_U r$. The equations are
$$
p'=-r|\phi'|^2,\quad Q'=e r^2 j,\quad
D'=1-Q^2/r^2-m^2r^2 w .
$$

Require $r,D>0$ throughout, $\phi(0)=\phi(1)=0$, $p(0)>0$, $D(0)=r(0)/p(0)$, $Q(0)=0$, $r(1)=Q(1)=1$, $p(1)=0$. In particular $p$ is nonincreasing and nonnegative, and $r\le1$.

For $p>0$ put
$$
Y=1-Q/r+w/4,\qquad S=rY^2/p-D .
$$
Direct differentiation gives the exact identity
$$
S'=\left|\frac{rY}{p}\phi'+(1/2+i e r)\phi\right|^2
 +\big[1/4-(e^2-m^2)r^2\big]w+w^2/16 .
$$
Indeed, the derivative of the first term in $S$ is $Y^2+2YQ/r+(rY/p)(w'/2-2erj)+(rY/p)^2|\phi'|^2$. Replacing $1/4$ in $Y$ by $h$ produces $2h-4h^2$ in the bracket in place of $1/4$, maximized at $h=1/4$.

If $\delta\le0$, this gives $S'\ge0$ a.e. and $S(0)=0$. Let $b_*$ be the first zero of $p$. From there onwards $p=0$ and the scalar vanishes by Raychaudhuri and the terminal condition; hence $r(b_*)=Q(b_*)=1$ and $\phi(b_*)=0$. These conclusions also hold when $b_*=1$. For $v<b_*$,
$$
\int_v^{b_*}|\phi'|^2\le p(v)/r(v),\quad
w(v)\le (b_*-v)p(v)/r(v),\quad
1-r(v)\le (b_*-v)p(v).
$$

Cauchy–Schwarz using the same endpoint estimate gives $|1-Q(v)|\le e(b_*-v)p(v)/r(v)$. Thus $Y^2/p\to0$ as $v\uparrow b_*$. Local absolute continuity before the first zero suffices for the monotonicity, contradicting $S\to-D(b_*)<0$. In particular the borderline is excluded. This necessity proof would also allow $0<D(0)\le r(0)/p(0)$.

## How the converse works

1. [Construct a late pulse](pulse.md) whose quadratic contribution to the increase in $D$ is positive on **every prefix**. Its power-law tail in an auxiliary time variable produces precisely the gap $\delta$. The beginning has a different phase velocity to keep the initial margin positive.
2. [Use disjoint dilates](matching.md) to make a whole sphere of such profiles. Solve backwards from the final sphere. The small late field uses little charge. Its decisive effect is to leave room between the radius and charge for the early field.
3. On an earlier logarithmic time interval, generate essentially all the charge at arbitrarily small *weighted* focusing cost. Choose one continuous even scale to hit the required charge exactly. This gives an odd family on $S^{2k}$ with all the inequalities strict.
4. [Transport the jets](jets.md). The remaining $k$ complex constraints form a continuous odd map to $\mathbb R^{2k}$, so Borsuk–Ulam supplies a zero. There is no diagonal passage to a smooth limit.
