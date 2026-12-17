# The whole plane and a fixed torus have the same infimum

We work in the positive-time class of [1, §1] in the [statement](statement.md). With $u=\log f$, write
$$
 I=\int f|\nabla u|^2,\qquad Q=\int f\|\nabla^2u\|_F^2,\qquad
 D=\int f\left(\|\nabla^3u\|_F^2-2\operatorname{tr}((\nabla^2u)^3)\right).
$$
For a periodic profile integrate over a cell with normalized Lebesgue measure. Scaling the mass cancels in $ID/Q^2$ and a spatial dilation scales the three normalized integrals in derivative orders 2, 4 and 6, so also cancels. We claim that $c_*$ equals the infimum of $ID/Q^2$ for $f=g^6$ with $g$ any strictly positive, nonconstant real trigonometric polynomial on **one fixed full-rank torus**. One may even require rational sine and cosine coefficients. This is a one-sided search principle; it does not yield certified two-sided approximation on its own.

## Heat identities and tails

For the heat convention in the question $I'=-Q$ and $I''=D$, as in [1, §2]. Here are details to address initial laws without moments. For $Y=X+\sqrt t Z$ with independent standard Gaussian $Z$, derivatives of the Gaussian kernel give
$$
 \frac{\partial^\alpha f_t}{f_t}(Y)
 =(-1)^{|\alpha|} t^{-|\alpha|/2}\mathbb E[\operatorname{He}_\alpha(Z)\mid Y].
$$
Here the probabilists' Hermite polynomials are defined by differentiating the standard Gaussian density. All finite moments of these normalized derivatives are bounded uniformly on compact intervals of positive times, by conditional Jensen. The same holds for spatial log derivatives of positive order, and for their time derivatives by the heat equation.

For a polynomial $G$ in such derivatives one can therefore differentiate its expectation by applying
$$
 \mathcal L G=\partial_tG-\tfrac12\Delta G-\nabla u\cdot\nabla G .
$$
In detail, insert a smooth cutoff equal to one on a radius-$R$ ball and zero outside the radius-$2R$ ball with first derivatives $O(1/R)$. On differentiating the cutoff integral the discrepancy from integrating $\mathcal L G$ with that cutoff is the integral of the cutoff times $\frac12\operatorname{div}(G\nabla f+f\nabla G)$. It goes to zero uniformly by integration by parts and the moment bounds. Tail errors vanish uniformly by Cauchy–Schwarz and uniform tightness of $Y$. Passing to the limit in the time-integrated formula is valid, and the limit integrands in time are continuous by the same uniform estimates. Now $\mathcal L\nabla u=0$ and $\mathcal L\nabla^2u=(\nabla^2u)^2$ by $\partial_tu=(\Delta u+|\nabla u|^2)/2$. The square rule $\mathcal L(v^2)=2v\mathcal L v-|\nabla v|^2$ yields both identities. Vanishing $Q$ would force affine $\log f$, impossible for a probability density on the plane; on a torus it forces constancy.

## Wrap a plane solution

Fix $t>0$ and reduce $Y$ modulo the spatial lattice dilated by $R$, writing $Y_R$ for a centered representative in a fundamental parallelogram. Its density $p_R$ relative to ordinary cell volume is positive and smooth (convolution with the wrapped Gaussian). The same kernel argument, or conditional expectation in the formula above, gives
$$
 \frac{\partial^\alpha p_R}{p_R}(Y_R)=
 \mathbb E\left[\frac{\partial^\alpha f_t}{f_t}(Y)\ \middle|\ Y_R\right].
$$
The conditional notation refers to the random variable inside the brackets, with both numerator and denominator evaluated at $Y$.

As $R$ grows every conditional expectation on the right tends to the original variable in every finite $L^p$ ($p\ge1$). Indeed first approximate that variable in $L^p$ by a bounded continuous function $a(Y)$. The error made by replacing $a(Y)$ with the measurable $a(Y_R)$ tends to zero by bounded convergence, since $Y_R=Y$ eventually for each sample. Use twice the approximation error by contractivity of conditional expectation. Nested lattices are unnecessary.

Products thus converge in $L^1$ by Hölder, including every term in the three functionals. In particular $Q$ stays positive for large $R$. By scale invariance one may now map back to the fixed torus. Approximate the smooth positive sixth root there in $C^3$ by real trigonometric polynomials, then round the finitely many coefficients to rationals. Positivity is open in the uniform norm and all three integrals are continuous here. This proves the torus infimum is no larger than the plane infimum.

## Return to the plane

Take $G=g^6$ on the fixed torus and start from a plane density proportional to $G(x)e^{-|x|^2/(2R^2)}$, following [1, §4] and [2, Lemma 8]. Put $S=R^2+t$. Completing the square gives the evolved density, up to a spatially constant factor,
$$
 e^{-|x|^2/(2S)}\,(P_{tR^2/S}G)(R^2 x/S),
$$
where $P_s$ is the torus heat operator. At fixed $R$ the ratio is continuous down to zero time: the factor multiplying the Gaussian is bounded above and below by positive constants and has bounded derivatives through order three, uniformly near zero, so Gaussian domination applies.

At zero time let $R\to\infty$. The log derivatives of the envelope add $-x/R^2$ to the score, $-\mathrm{Id}/R^2$ to the Hessian and zero at third order. Their contributions vanish by rescaling $x=Rz$ under the Gaussian. The remaining continuous periodic integrands average to their constant modes: trigonometric approximation reduces this to $e^{-R^2|k|^2/2}\to0$ for $k\ne0$. This also applies to the normalizer. Thus plane ratios at positive times approximate the periodic ratio, proving the reverse inequality.

## A finite profile always admits strict descent

Use the unnormalized integrals for $f=g^6$. The proof in [lower.md](lower.md) and the transfer above imply $D>0$ for every such nonconstant profile. Let $k$ be a frequency of maximal Euclidean length with nonzero coefficient $A$. Among sums of five supported frequencies, only five copies of $k$ can produce $5k$, by projection onto its direction.

The first variations of $I,Q,D$ have densities (against variations of $g$) that are homogeneous differential polynomials of degree five, using the [denominator-free expressions](upper.md) and periodic integration by parts. Their coefficients at $5k$ can therefore be computed on the formal single exponential $g=A e^{ik\cdot x}$. There both second and third log-derivative numerators vanish identically. Every monomial contributing to $Q,D$ contains at least two such factors, so their first variations vanish on that exponential, also after integration by parts. For $I=36\int g^4|\nabla g|^2$ the variation density is
$$
 36(-4g^3|\nabla g|^2-2g^4\Delta g),
$$
giving the nonzero coefficient $216|k|^2 A^5$. Here the dot products are extended bilinearly when extracting polynomial coefficients.

Thus the variation density of $ID/Q^2$ has nonzero coefficient $216(D/Q^2)|k|^2 A^5$ at $5k$. Some real sine or cosine variation with appropriate sign strictly improves the quotient at sufficiently small amplitude, preserving positivity. Rational amplitudes suffice. This rules out attainment by the indicated finite polynomials; it does not exclude a smooth infinite series, a plane optimizer or a limiting singular profile.

References [1] and [2] are in the [proposal](statement.md).
