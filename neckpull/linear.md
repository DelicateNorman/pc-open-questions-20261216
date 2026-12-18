# Radius response

Notation from [the model](model.md). All the following formulas are at fixed $0\le m<1$. In physical arclength $s$, use $p=u'$, $B=s/r^2$, and the Dirichlet operator
$$
 L=-\partial_s^2-B\partial_s-f'(u),\qquad
 Q(z)=\int_0^\infty r(z'^2-f'(u)z^2)\,ds.
$$

## Differentiability

For smooth tests supported inside the half-line, expansion using the field equation gives
$$
 Q(z)=\int r u^2 ((z/u)')^2+\int r(g(u)-f'(u))z^2.
$$
The last coefficient is positive inside since $g=f/u$ is strictly decreasing with negative derivative there. The lower bound by the second term extends by density to the weighted Dirichlet form space. In fact $Q$ controls the weighted $L^2$ norm. Otherwise a normalized sequence with vanishing $Q$ has bounded weighted derivative norm since $f'$ is bounded. Its mass goes to zero on compact subintervals away from zero and at infinity by the second term (the coefficient tends to $-f'(1)>0$). Arbitrarily little mass fits near zero by the derivative bound and Dirichlet trace. This is impossible.

Consequently $L$ has bounded inverse from $L^2(r\,ds)$ to weighted $H^2$ with zero trace, by coercivity and then the equation for the second derivative. For the implicit function theorem use the ODE $-u''-B u'-f(u)=0$ in these spaces with perturbations of the solution, fixing the weight at the base radius. The coefficients are smooth for nearby radii and the nonlinearity is smooth on a neighborhood of $[0,1]$ (use its original analytic formula). The maps on the perturbations are smooth by the one-dimensional $H^2$ embedding. The local branch stays positive by the initial slope and uniform closeness away from zero; the limit at infinity is 1, and no maximum above 1 is possible by the equation. Any two such solutions agree: if $u_1$ starts steeper, then where $u_1>u_2$,
$$
 (r(u_1'u_2-u_2'u_1))'=r u_1 u_2(g(u_2)-g(u_1))>0.
$$
Thus $u_1/u_2$ would keep increasing from a value above 1. This proves the branch tracks the minimizer. The energy is smooth as well; the well value and first derivative vanish at the end state.

## Two formulas and a sign competition

Writing $e=p^2/2+V(u)$, the first variation at fixed $s$, or at fixed $t$ of the conformal representation, gives
$$
 P=E'(a)=\int_0^\infty \frac a r e\,ds
 =\frac2a\int_0^\infty r V(u)\,ds .
$$
Alternatively sandwich the difference quotient by testing each optimum at the other radius, or just use the conformal profile at the given radius as a touching upper bound. Set
$$
 h=-\partial_a u,\qquad F=2as p/r^4.
$$
Differentiating the ODE at fixed $s$ yields $Lh=F$. A second differentiation of the energy and integration by parts, using $(ap/r)'+af/r=-rF$, give
$$
 P'=D-Q(h),\quad D=\int_0^\infty\frac{s^2}{r^3} e\,ds,\qquad
 Q(h)=\int rFh\,ds=\sup_z\left(2\int rFz\,ds-Q(z)\right).
$$
The supremum identity is completion of the square in the Dirichlet form. By testing negative parts, $L^{-1}$ preserves nonnegativity. Since $L(sp)=aF+2f$, we get $0\le ah\le sp$. In particular relaxation *lowers* $P'$ compared with the positive frozen-profile derivative. The bound on $ah$ alone does not decide its sign.
