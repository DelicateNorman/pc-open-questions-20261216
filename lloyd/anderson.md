# The Anderson derivative without Cauchy moments

Notation is from [the question](statement.md). Fix the number of vertices and
$p$. We allow any real symmetric $H$ invariant under the transitive action,
in a fixed compact set. Write
$$
 K=R_0,\quad b=b_0,\quad z_j=K_{oj}/b,\quad
 x_j=(\Im z_j)^2,\quad y_j=(\Re z_j)^2,\quad u_j=x_j+y_j .
$$
Then $q_j(0)=b u_j$. Since $-\Im K=K K^*$ is positive definite
and has constant diagonal $b$, $x_o=1$ and $x_j<1$ for $j\ne o$.
The same identity at shift $1+t$ has the extra factor $1+t$ on the right.
It follows by subtracting the adjoint resolvent. In particular $b_t$ stays
bounded away from zero on our compact set for $0\le t\le1$.

Let $Z$ have law $\mathrm{Beta}(1-p,p)$, so **$Z/(1-Z)$ has the law of $U$**.
We will show
$$
 A=1+t p\sum_{u_j>0} b u_j F(x_j,u_j)+t^2 C_A(H)+o(t^2),
 \qquad
 F(x,u)=\frac2u\left[x+\mathbb E
 \frac{\sqrt{(1-xZ)(1+(u-x)Z)}-1}{Z}\right].
$$
Here and below remainders in this display are uniform on the compact set,
and $C_A$ and the summed linear coefficient are continuous.

## Second-order expansion

For real $v$ write $D=(H+\operatorname{diag} v+iI)^{-1}$,
$f(v)=\|D e_o\|^{2p}$. This is the unnormalized integrand.
Its derivatives of every fixed order are bounded independently of $v,H$.
Indeed $\|D\|\le1$, and each derivative of $D e_o$ is a sum of products
of resolvents and coordinate projections ending in $D e_o$.
Each derivative of its squared norm $g$ is therefore bounded by a constant
times $g>0$. In differentiating $g^p$ the inverse powers of $g$ cancel.

Let $P_j(t)$ translate by $t V_j e_j$ and average. Write
$D_j(t)=(P_j(t)-I)/t$. With
$\delta_s f=f(v+s e_j)+f(v-s e_j)-2f(v)$,
$$
 D_j(t)f(v)=\frac1\pi\int_0^\infty\frac{\delta_s f}{s^2+t^2}\,ds,
 \qquad L_j=D_j(0).
$$
These operators are bounded uniformly from bounded $C^{k+2}$ to bounded
$C^k$, by splitting at one. Moreover
$$
 (D_j(t)-L_j) f=-\frac{t^2}{\pi}\int_0^\infty
 \frac{\delta_s f/s^2}{s^2+t^2}\,ds
 =-\frac t2 \partial_{jj}f+O(t^2)
$$
in that latter norm with four extra bounded derivatives: after subtracting
$\partial_{jj}f$ the numerator is $O(\min(s^2,1))$.
Expand the finite product of $I+tD_j(t)$ at $v=0$.
This gives first coefficient $\sum L_j f$ and second
$\sum_{i<j}L_i L_j f-\frac12\sum_j\partial_{jj} f$.
Higher products are bounded by the available derivatives. Dependence on $H$
is continuous, for example by the same derivative estimates including
real matrix directions. Multiplying by the smooth $b_t^{-p}$ preserves
the expansion. No raw first or second moment of $V_j$ is used.

## Computing the linear term

In a single coordinate suppress $j$, writing $x,y,u,z$ for that site.
A shift $s$ changes $K_{oo}$ by $-K_{oj}^2/(1/s+K_{jj})$.
Set $w=(1/s+\Re K_{jj})/b$. Then the new negative imaginary part
divided by $b$ is
$$
 1+\delta(w),\qquad
 \delta(w)=\frac{y-x+2w\,\Re z\,\Im z}{1+w^2}.
$$
Thus $b^{-p}L_j f(0)$ is $b/\pi$ times the symmetric principal value
integral of $(1+\delta)^p-1$ over the real $w$ axis. Shifting the symmetric
cutoff by a fixed number has vanishing effect since the tails are $O(1/|w|)$.
The principal value integral of $\delta$ is $\pi(y-x)$.

For $s\ge0$,
$$
 s^p=\frac{p\sin(\pi p)}{\pi}
 \int_0^\infty h^{p-1}\log(1+s/h)\,dh
$$
by parts and the beta integral. Apply this at $1+\delta$ and $1$,
subtracting also the tangent term $p\delta$. The logarithmic remainder
$\log(1+\delta/(1+h))-\delta/(1+h)$ is nonpositive, so one may
integrate in either order by Tonelli. The resulting power remainder
is integrable (bounded locally, quadratic in the tails).
Putting back the linear term is legitimate by its explicit principal value.

For $Z=1/(1+h)$, the numerator in the logarithm after taking the ratio
is $(w+Z\Re z\,\Im z)^2+(1-xZ)(1+yZ)$, the denominator $1+w^2$.
The integral of this log ratio in symmetric principal value is
$2\pi(\sqrt{(1-xZ)(1+yZ)}-1)$: translating the first logarithm costs
zero in the limit by cancellation of the two endpoints, then differentiate
in the positive square root. The weight
$(\sin(\pi p)/\pi)h^{p-1}dh$ becomes the beta probability element
divided by $Z$ (reversing orientation). Hence the contribution before
normalization is $2pb$ times the expectation in $F$.
Finally
$$
 b'_0=\Re (K^2)_{oo}-b
 =b^2\sum_j(y_j-x_j-u_j)=-2 b^2\sum_j x_j.
$$
The derivative of $b_t^{-p}$ therefore adds the missing $2pb\sum_j x_j$.
A zero $u_j$ contributes zero without any division.
