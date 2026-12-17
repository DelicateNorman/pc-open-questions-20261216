# Fixed-phase classification for the shallow-water cubic, without a degree bound

For the dispersion curve $W=(1+u^2)v+u=0$, set $y_s=-s/(1+s^2)$ and $r(s)=(s,y_s)$. Let $K$ be any odd complex polynomial. In [Shi, arXiv:2611.22194v1, Remark 9.26(iii)](https://arxiv.org/pdf/2611.22194v1), equality to the phase (9.14) for $P=WK$ reduces to
$$
(s+t)K(r(s)-r(t))=(s-t)K(r(s)+r(t)). \tag{1}
$$
The source reports a linear computation through total degree 15 in $K$. Here is an unrestricted proof.

Write $F(u,v)=K(u,v)/u=\sum_{\ell=-1}^m u^\ell A_\ell(v)$ with $A_m\ne0$, omitting the zero solution. Equation (1) is the identity
$$F(s+t,y_s+y_t)=F(s-t,y_s-y_t)$$
in the rational function field $\mathbb C(s,t)$. The left side must be even in $t$. At $t=\infty$, $y_t=-1/t+O(t^{-3})$, so its leading power is $t^m A_m(y_s)$. Since $y_s$ is nonconstant, $m$ must be even (this also rules out $-1$). The coefficient of $t^{m-1}$ then vanishes:
$$m s A_m(y_s)-A_m'(y_s)+A_{m-1}(y_s)=0.$$
Use the same identity at $1/s$, since $y_{1/s}=y_s$. Subtract to get $m(s-1/s)A_m(y_s)=0$, forcing $m=0$. Thus $K=u A(v)+B(v)$, with $B=A'$ by the same coefficient.

At $t=0$ the linear coefficient of the even rational function must vanish. As $y'_0=-1$,
$$-A'(y_s)-B'(y_s)/s-B(y_s)/s^2=0.$$
Substitute $B=A'$ to obtain $y_s A''(y_s)=A'(y_s)$. Hence $v A''(v)=A'(v)$ identically. Comparing powers leaves only degrees 0 and 2, proving
$$K=\alpha u+\beta v(uv+2).$$
Conversely constant $A$ works, and for $A=v^2$ the difference of the two values of $F$ is
$4 y_s y_t+4(s y_t-t y_s)/(s^2-t^2)=0$. These are rational identities, so specializations lost to intermediate division do not restrict the resulting polynomial identity (1) after clearing denominators. In particular the argument does not require regularity of $F$ at $u=0$ or evaluations of $r$ at its poles. The two limits are formal expansions at generic $s$.

This proves uniqueness **conditional on the phase**. It does not show that every three-soliton symbol on the cubic has that phase.
