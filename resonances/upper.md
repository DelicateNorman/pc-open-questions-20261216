# Upper bound with positive strengths and positive damping

We give a construction with uniform error $O(\eta)$ from the [ideal response](gap.md), using $O(\eta^{-1}\log(1/\eta))$ terms. The endpoint issue is that a uniform imaginary shift of a square-root edge can cost order $\sqrt\eta$ there. We taper the widths instead. In the following $s=\omega^2\in[1,4]$, $1\le\omega\le2$, and $0<\eta<1/4$.

## A graded continuous family

Choose the polynomial $T$ by $T(0)=1$, $T'(v)=420v^3(1-v)^3$, so $T(1)=4$. Set
$$
 p(v)=\rho(T(v))T'(v),\qquad
 I_\eta(\omega)=\int_0^1\frac{p(v)\,dv}{T(v)-s-i\eta\omega T'(v)}.
$$
This is a continuous family of admissible band oscillators with strengths $p(v)dv$, squared centers $T(v)$ and damping $\eta T'(v)$. Put $r=\min(v,1-v)$. The factors $T(v)-1$ and $4-T(v)$ have fourth-order zeros at the respective endpoints, with strictly positive residual factors on the closed interval. Thus $p$ is analytic in a complex neighborhood of $[0,1]$ (use these factors under the square roots), and $p(v)=O(r^5)$.

Deform to the polygonal path $\zeta=v-i\delta r$ for small fixed $\delta>0$. For $0\le h\le\delta r$,
$$
 \operatorname{Re} T'(v-ih)\ge c r^3,\quad |T'(v-ih)|\le C r^3,\quad
 |p(v-ih)|\le C r^5 .
$$
Indeed both factors in $T'$ change relatively by $O(\delta)$ before cubing. Integration in $h$ gives $\operatorname{Im}T(v-ih)\le-c h r^3$.

The damped denominator has strictly negative imaginary part in this wedge away from the endpoints. Endpoint connectors vanish by the numerator bound and the lower bound $c\eta r^3$ for the denominator modulus. For the ideal band integral use first the denominator $T(v)-s-i\tau$ with $\tau>0$. Deform the same way and let $\tau\downarrow0$ on the path, where the integrand is bounded in modulus by $Cr^5/r^4=Cr$. This computes the boundary value including at either endpoint.

On the path, both limiting undamped and damped denominators have modulus at least $c\delta r^4$. Subtraction therefore gives an absolute difference of integrands bounded by $C\eta r^5 r^3/r^8=C\eta$. The path has bounded length. This proves a uniform $O(\eta)$ approximation of the band part.

## Positive quadrature

Return to the real integration interval. Discard $r<\eta$. Its total strength is $O(\eta^6)$ and its contribution to $I_\eta$ is at most $C\int_0^\eta r^2/\eta\,dr=O(\eta^2)$. On the retained interval let
$$
 k(v)=(T(v)-s-i\eta\omega T'(v))^{-1}.
$$
For each retained real center $v_0$, put $r_0=\min(v_0,1-v_0)\ge\eta$. On the complex disk $|v-v_0|\le c_0\eta$ with small absolute $c_0$,
$$
 |k(v)|\le C/(\eta r_0^3)\le C\eta^{-4}.
$$
Indeed the denominator at the center has imaginary part of magnitude at least $c\eta r_0^3$; on this disk its derivative is bounded by $C(r_0^3+\eta r_0^2)$ by the formula for $T'$. Choose $c_0$ small enough to lose at most half the center bound.

Divide $[\eta,1-\eta]$ into $O(1/\eta)$ intervals of length at most $c_0\eta$. By Taylor expansion around each midpoint and Cauchy's estimate, a polynomial of degree $q=\lceil 6\log_2(1/\eta)\rceil$ approximates $k$ there with uniform error at most $C\eta^{-4}2^{-q}\le C\eta^2$. Use positive Gaussian quadrature with $q+1$ nodes per interval for the weight $p(v)dv$, independent of $\omega$. Only exactness through degree $q$ and positivity are needed. Alternatively, represent the normalized first $q$ moments by a convex combination of at most $q+1$ points of the compact moment curve (Carathéodory's theorem), then restore the interval mass and discard zero weights. The quadrature error is at most twice the approximation error times the interval mass. Summing costs $O(\eta^2)$, and the retained strength is matched exactly.

At every node use the positive quadrature weight as strength, squared resonance $T(v)$ and damping $\eta T'(v)$. To match total strength two put the discarded strength together with $16/9$ into one more oscillator with squared resonance $\eta$ and damping $\eta$. On $[1,2]$ this approximates $-16/(9s)$ to $O(\eta)$ by direct subtraction. The result has positive parameters, respects the sum exactly and approximates the ideal response uniformly, so its maximum modulus is at most $1/3+C\eta$.

Take $\eta=C_0\log N/N$ for a sufficiently large fixed $C_0$. The count is at most $N$ for all sufficiently large $N$, proving the claimed upper estimate. There is slack in the path estimates, the quadrature order and the low resonance choice. This proof gives no sharp leading constant.
