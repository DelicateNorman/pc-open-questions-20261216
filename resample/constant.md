# A second computation of the scale

This supplementary calculation gives the prefactor of the product in the proposed resampling scale. Continue with [the identified limit](identify.md). Since $Y(t)=d t^{-b}$ for $d=Y(1)>0$,
$$
 P_n\sim \frac{n^b}{dL(n)}.
$$
For $\nu=(1+b)/2$, we obtain
$$
 d=\begin{cases}
 \displaystyle\frac{c\,2^{2b-1}\Gamma(\nu)\Gamma(2-b)}
 {b(b+1)\Gamma(2-\nu)} & 0<b<2,\\
 2c/3 & b=2 .
 \end{cases}
$$
In particular the log case in the **frequency difference** at $b=1$ gives $d=c$, with no extra slowly varying factor in $P_n$ there.

Indeed by (8), $\Phi_{tt}=b\Phi_t/t+(p^2/4)\Phi$. The solution with value one at zero and tending to zero at infinity is
$$
 \Phi(t,p)=\frac1{\Gamma(\nu)}\int_0^\infty y^{\nu-1}e^{-y-p^2t^2/(16y)}dy .
$$
The boundary values follow by domination, and differentiation under the integral gives the equation by integrating the derivative of $y^{\nu-1}e^{-y-p^2t^2/(16y)}$ over $y$. The solution defined in [identify.md](identify.md) also decays since $Z\ge p-b/t$; uniqueness follows by the interior maximum principle for the difference. Using $f_p=-4Y\Phi_t/p^2$ and substituting $z=t^2/(16y)$ yields
$$
 f_p(\xi(t))=\frac{d\,2^{1-2b}}{\Gamma(\nu)}
 \int_0^\infty z^{-\nu}e^{-t^2/(16z)-p^2z}dz .
$$

Subtract at $0<p<q$ and let $t\downarrow0$. The difference is integrable at zero since $\nu<2$. Using $e^{-p^2 z}-e^{-q^2 z}=\int_p^q2sz e^{-s^2 z}ds$ gives
$$
 2K(p,q)=d\frac{2^{2-2b}\Gamma(2-\nu)}{\Gamma(\nu)}\int_p^q s^{b-2}ds.
$$
For $b<2$, independently rewrite the first quotient in (9)'s kernel as $x^2\int_0^1(1-r)e^{-prx}dr$. Subtracting the second and using Tonelli yields
$$
 K(p,q)=c\Gamma(2-b)\int_0^1(1-r)r^{b-1}dr\int_p^q s^{b-2}ds .
$$
The first integral is $1/(b(b+1))$. For $b=2$ use $K(p,q)=c(q-p)/6$. Comparison gives both constants.
