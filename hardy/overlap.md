# A strictly positive matrix element per used block

Use [the packet notation](packets.md). With $h_{L,y}(x)=g_{L,y}(x+y)^2$, the normalized two-particle wave for carrier $c>0$ is $\sqrt{2}\,i\sin(c(x_1-x'_1))g_{L,y}(x)g_{L,y}(x')$. Thus
$$
 M_{L,y}=\iint h_{L,y}(x)h_{L,y}(x+z)
 \frac{\cos z_1-\cos(2z_1)}{|z|^{3+a}}\,dx\,dz.
$$
The sign here uses the same carrier order in both wedges.

## Bulk limit

Set $d_0=1/(4\pi)$ and $\operatorname{sinc}(t)=\sin(t)/t$, continued by one at zero. For all the used labels, uniformly on compact $x$-sets,
$$
 g_{L,y}(x+y)\to g(x)=d_0^{3/2}\prod_{i=1}^3\operatorname{sinc}(x_i/4).
$$
Indeed the cutoff is identically one there eventually and the normalized frequency sums are Riemann sums. The limit has squared norm one by Plancherel. Each translated finite envelope also has squared norm one, and they are uniformly bounded by $(D/L)^{3/2}$. Therefore $h_{L,y}\to h=g^2$ in $L^1$, uniformly in the used labels: first bound mass outside a large compact set by total mass minus mass inside. Their autocorrelations converge uniformly in $z$ by the uniform supremum bound and $L^1$ convergence. The displayed cosine-difference kernel is absolutely integrable because its numerator is $O(|z|^2)$ at zero and bounded at infinity. This proves convergence to the expression with $h$ in place of $h_{L,y}$, denoted by $M$.

## Frequency estimate

Use $\widehat h(\xi)=\int e^{-ix\cdot\xi}h(x)\,dx$. Squaring the sinc product convolves one-dimensional frequency indicators, giving
$$
 \widehat h(\xi)=\prod_i (1-2|\xi_i|)_+,\qquad
 \int |\widehat h(\xi)|^2\frac{d\xi}{(2\pi)^3}
 =\frac{(2/3)^3}{(4\pi)^3}.
$$
Fourier inversion of the autocorrelation and the cosine integral in [occupations.md](occupations.md) give
$$
 M=C_a\int |\widehat h(\xi)|^2\left(|\xi+2e|^a-|\xi+e|^a\right)\frac{d\xi}{(2\pi)^3}.
$$
Indeed use the cosine product formula, introducing $1-\cos$ before integrating the individual terms. The two shifts of each sign give equal integrals by evenness; Fubini for the original product uses absolute integrability of the difference kernel. On the support, the squared radii differ by $3+2\xi_1\ge2$, with the larger less than $9$. The derivative of $u^{a/2}$ on this range is at least $(a/2)3^{a-2}$. This gives $M\ge M_0$ as claimed.
