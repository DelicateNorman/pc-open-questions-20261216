# The two ends of the force curve

[Model](model.md) • [linear response](linear.md). We claim the following strict signs for every $0\le m<1$:
$$
 P'(a)<0\quad\text{if }\ell=\operatorname{asinh}(1/a)\ge6,\qquad
 P'(a)>0\quad\text{if }a\ge6.
$$

## Wide neck

For $a\ge6$ integration of the mechanical energy identity gives
$$
 p^2=2V+2\int_s^\infty Bp^2\,ds
 \le g(u)(1-u^2)+p(1-u)/a\le g(u)^2+p\,g(u)/a.
$$
Here $B\le 1/(2a)$ and $p$ decreases. Hence $p\le2g(u)$, and for $s>0$
$$
 \frac{aF}{2f}\le \frac{2a^2 s}{r^4 u}
 \le \frac{2\sqrt2}{a^2}+\frac{3\sqrt3}{8a}<\frac14.
$$
Use $1/u\le\coth(s/\sqrt2)\le 1+\sqrt2/s$ and maximize $2x/(1+x^2)^2$. Comparing $L(ah)=aF$ with $L(sp)=aF+2f$ gives $ah\le sp/4$. Thus
$$
 Q(h)=\int r Fh\le\int \frac{s^2p^2}{2r^3}<D.
$$

## Narrow neck

Use $J=v_t(0)$, so $0<v_t\le J$. Since $v_{tt}=-a^2\cosh^2t\, f(v)$ with $0\le f\le1$, we have
$$
 0\le Jt-v(t)\le \frac{a^2}4(t^2+\sinh^2t),\qquad
 \frac{1}{2\ell}\le J\le \frac{3}{2\ell}.
$$
The second pair follows by taking $t=\ell$ and using $v(\ell)=u(1)\ge\tanh(1/\sqrt2)>1/2$. The scaled frozen term satisfies
$$
 \frac{a^2D}{J^2}\le \frac12\int_0^\infty \tanh^2 t\,\operatorname{sech}^2t\,dt+
 \frac{a^2}{J^2}(\ell/2+1)
 \le \frac16+\frac{144\cdot4}{40000}.
$$
Indeed its gradient part uses $v_t\le J$, and its unscaled potential part is $\int\tanh^2 t\,V(v)\,dt$. For $s\ge1$ use $dt\le ds$ and $V\le\operatorname{sech}^2(s/\sqrt2)/2$. Also $a\le1/200$ and $\ell^k/\sinh^2\ell$ decreases here for $k=1,2,3$.

Now put $T=3$, $b_T=\tanh T$ and use the trial function
$$
 z(s)=(J/a)\eta\psi(t),\qquad \eta=49/50,\qquad
 \psi(t)=\tanh t-t b_T/T\quad(0\le t\le T),
$$
extended by zero. It is nonnegative and $\int\psi_t^2=b_T-b_T^3/3-b_T^2/T=:N\ge1/3$, since $9/10<b_T<1$. On the support:
* $v\le J T\le 3/4$, so $-f'(v)\le4$. Indeed $(2j+1)(9/16)^j\le 3$ for all $j\ge1$ by checking the first term and the ratios.
* $\int_0^T\cosh^2t\,dt<53$, hence $v_t/J\ge 1-53a^2/J\ge1-53\cdot12/40000>\eta$.

In the scaled supremum for $Q(h)$ the source term is
$$
 \frac{2a^2}{J^2}\int rFz\,ds
 =4\eta\int_0^T \tanh t\,\operatorname{sech}^2 t\,(v_t/J)\,\psi\,dt
 \ge 2\eta^2 N,
$$
by $-\psi_{tt}=2\tanh t\,\operatorname{sech}^2t$ inside and zero endpoint values. The cost is at most $\eta^2 N+4\cdot53/40000$ in the same scale by $|\psi|\le1$ and the conformal form of $Q$. Consequently
$$
 \frac{a^2Q(h)}{J^2}\ge\frac{\eta^2}{3}-\frac{212}{40000}>
 \frac{a^2D}{J^2}.
$$

## What this implies

Continuity and the endpoint signs force a global minimum strictly inside $(1/\sinh 6,6)$. They do not exclude further stationary points inside.

In fact, as $a\downarrow0$ we obtain
$$
 P(a)\sim\frac1{2a\ell^2},\qquad P'(a)\sim-\frac1{2a^2\ell^2}.
$$
First $J\ell\to1$: take $t=\operatorname{asinh}(A/a)\sim\ell$ for fixed $A>0$. The lower bound on $Jt$ is $\tanh(A/\sqrt2)$; the limsup is at most $1+A^2/4$. Send $A$ separately to infinity and to zero. On compact $t$ intervals $v_t/J\to1$ by the acceleration bound. For $aP/J^2$ the kinetic part tends to $\frac12\int_0^\infty\operatorname{sech}^2t\,dt=1/2$ by domination, and the potential contribution vanishes by the same estimate as for $D$. Similarly $a^2D/J^2\to1/6$. For $a^2 Q(h)/J^2$ use $ah\le sp$ to bound it above by $2\int\tanh^2 t\,\operatorname{sech}^2t\,dt=2/3$. In the trial argument take any fixed $T$ with $\eta=1$ and let $a\to0$ first. The source converges to $2N$, the cost to $N$, since $v$ tends to zero on this support and $a^2\cosh^2t$ tends to zero there. Finally $N\to2/3$ as $T\to\infty$. All these narrow-neck estimates are uniform in the indicated range of $m$.
