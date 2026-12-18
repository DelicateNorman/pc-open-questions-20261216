# A mean-square bound for all N

Use the [statement](statement.md), but allow $N\ge 2$. Absorb $1/(2\pi)$ into the unit of time. Write $\mathbb E$ for normalized surface integration on the centered sphere and $P$ for projection in $L^2$ onto the flow-invariant functions, equivalently long-time averaging almost everywhere. See [details on invariance](range.md). Put
$$
 f=\frac1N\sum_j z_j^2,\qquad
 h=\frac2N\sum_{j<k}\frac{z_j-z_k}{\bar z_j-\bar z_k}.
$$
Here $h=(1/i)\dot f$ by pairing opposite interactions. Thus $Ph=0$: integration along a trajectory telescopes a bounded function. A radial empirical time average would force $Pf=0$.

We propose the bound
$$
 \mathbb E |Pf|^2\ \le\ \frac2N-\frac1{V_N}\ <\ \frac{2}{7N},
 \qquad V_N=\frac{2(N-1)}{N}\big(1+2(N-2)c\big),\quad
 c=1+3\log(3/4).
$$
For $N=4$ a separate [finite certificate](four.md) improves this to $3/125$.

## Computation

In a real orthonormal basis of the centered space write $z=\sqrt N\,w$ with $w$ uniform on the unit complex sphere in $d=N-1$ coordinates. Then $f=\sum w_r^2$ and each pair phase is $U/\bar U$ for $U=a\cdot w$, $a$ the real unit vector corresponding to $(e_j-e_k)/\sqrt2$.

By independent coordinate phases and the uniform-simplex law of $(|w_r|^2)$, $\mathbb E|f|^2=2/(d+1)=2/N$. Rotating the real basis to make $U=w_1$ gives $\mathbb E[f\bar U/U]=1/d$; all other terms vanish by their phases. Hence $\mathbb E[f\bar h]=1$.

Pair phases on disjoint pairs have zero correlation by orthogonality. To see this and to compute the adjacent case, normalize a standard circular complex Gaussian vector by its length to obtain $w$. The phases do not see the normalization. Two edges with one shared vertex have coefficient vectors of inner product $\pm1/2$. Flipping an edge has no effect, so take $\rho=1/2$. Up to the common normalizing factor the two linear forms are then distributed as $A,\rho A+\sqrt{1-\rho^2}\,B$ for independent standard complex Gaussians $A,B$.

Condition on their underlying magnitudes $|A|,|B|$ and rotate $A$ to the positive real axis. Write $R=\rho|A|$, $S=\sqrt{1-\rho^2}|B|$. The product of the first phase with the conjugate of the second averages over $\theta$ as
$$
 \frac1{2\pi}\int_0^{2\pi}\frac{R+S e^{-i\theta}}{R+S e^{i\theta}}\,d\theta
 = (1-S^2/R^2)_+ .
$$
Expand the inverse denominator in the smaller ratio; the equality case is null. The random ratio $x=|B|^2/|A|^2$ has density $(1+x)^{-2}$ since the squares are independent exponentials. The result is
$$
 \int_0^{1/3}\frac{1-3x}{(1+x)^2}\,dx=1+3\log(3/4).
$$
Each edge has $2(N-2)$ neighbors, so $\mathbb E|h|^2=V_N$. Orthogonal projection is contractive and $P(f-h/V_N)=Pf$. Expanding the norm proves the first inequality.

For the second, $c<137/1000$ by retaining seven terms of the positive series for $-\log(1-1/4)$. It suffices to show
$$
 7N^2-24(N-1)\big(1+2(N-2)\cdot137/1000\big)>0 .
$$
The leading coefficient is $53/125$ and the discriminant is $-2316/15625$. The proof at $N=2$ needs no adjacent edges and gives zero for the first bound. This calculation does not prove the conjectured zero at larger $N$.

## Independent two-edge integral

Write $U,V$ for the correlated unit-variance circular Gaussian pair with real covariance $\rho=1/2$. Insert the two Laplace integrals for $1/(|U|^2|V|^2)$ in the expectation of $U^2\bar V^2/(|U|^2|V|^2)$. Absolute integrability follows since the quotient has modulus one. For tilt $\exp(-s|U|^2-t|V|^2)$ the Gaussian normalization is $1/D$ and the new cross covariance is $\rho/D$, by inverting the precision matrix, where $D=1+s+t+(1-\rho^2)st$. The two Gaussian pairings give
$$
 \int_0^\infty\!\!\int_0^\infty\frac{2\rho^2}{D^3}\,dt\,ds
 =\int_0^\infty\frac{ds}{(1+s)^2(4+3s)}
 =1+3\log(3/4).
$$
The [pair check](pairs.py) differentiates the rational-logarithmic primitive and evaluates its endpoints.
