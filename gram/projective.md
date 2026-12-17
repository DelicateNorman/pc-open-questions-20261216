# A degree-four contraction interval

Use the notation of the [question](statement.md). All message spaces below have finite dimension. Scaling an input by a positive scalar or rescaling a whole vertex tensor has no effect on the normalized output. Normalize each positive Gram matrix $G$ to lie between $I$ and $(1+c)I$ in Loewner order, with $c=\kappa-1$. Transposition on a bond is an isometry for the distance used here.

Let $c_*$ be the unique root in $(3,4)$ of
$$
 c^5-40c^3-16c^2+336c+16=0 .
$$
We show that synchronous updates converge from arbitrary trace-one PSD initial messages to a unique fixed point for $\kappa\le 1+c_*\simeq4.09667982$. Below the endpoint they are geometrically contractive on positive messages. With maximum degree three these conclusions hold up to $\kappa=5$ instead.

## Infinitesimal bound on a product input

For positive definite $A,B$ put
$$
 d_H(A,B)=\log\frac{\lambda_{\max}(A^{-1/2}BA^{-1/2})}
                         {\lambda_{\min}(A^{-1/2}BA^{-1/2})}.
$$
Equivalently this is the oscillation over nonzero vectors $v$ of $\log(v^\dagger Bv/v^\dagger Av)$. It is a metric on trace-one matrices: the triangle inequality follows by adding log ratios, and zero distance implies proportionality. Use the maximum over directed edges.

Join inputs $A_i$ and $B_i$ by $M_i(t)=A_i^{1/2}\exp(tX_i)A_i^{1/2}$, $X_i=\log(A_i^{-1/2}B_i A_i^{-1/2})$. Keep the path unnormalized. Diagonalize $X_i$ in an orthonormal basis; writing $u_{ij}$ for the basis vectors multiplied by $A_i^{1/2}$ gives
$$
 M_i(t)=\sum_j e^{t x_{ij}}u_{ij}u_{ij}^\dagger .
$$
Every $X_i$ has spectral range at most the maximum message distance $D$. For $D>0$ subtract the individual minimum and divide each list $x_{ij}$ by $D$, obtaining values $y_{ij}\in[0,1]$.

For a unit test vector on the output leg, the unnormalized quadratic form is the contraction of $G$ with the product of the input matrices and the output projector (conjugate vectors as required by the transpose convention). Differentiate its logarithm. Up to the common additive sum of minima and the factor $D$, the result is the mean of $S=\sum_i Y_i$ under a tilt by a weight in $[1,1+c]$. Indeed the independent indices $j$ have probabilities proportional to $e^{t x_{ij}}\|u_{ij}\|^2$ on each leg, $Y_i=y_{ij}$, and the weight is the expectation of $G$ on the normalized product vector. This handles noncommuting inputs without making a joint diagonalization assumption. Normalizing the output cancels in differences of log derivatives.

For a product law the maximal and minimal possible tilted means $r,l$ are determined by
$$
 r=\mathbb ES+c\,\mathbb E(S-r)_+,\qquad
 l=\mathbb ES-c\,\mathbb E(l-S)_+ .
$$
For example, the maximum of $\mathbb E[w(S-r)]$ over $1\le w\le1+c$ is zero precisely at the first root, with the larger weight above the root. Both equations have unique solutions. Increasing $S$ in convex order increases $r$ and decreases $l$.

With $h$ input legs (pad with deterministic zeros if needed), the worst spread at fixed mean is thus bounded by that for $S\sim\operatorname{Bin}(h,p)$, $p=\mathbb ES/h$. First replace each independent variable in $[0,1]$ by a Bernoulli of the same mean using the chord bound for convex functions. Equalizing two Bernoulli parameters at fixed sum increases the expectation of every convex function of their sum: the coefficient of their product is a nonnegative second difference. Iterating, always pairing the highest and lowest parameters, gives convergence to equal parameters by decrease of the sum of squared deviations. Reflection allows $0\le p\le1/2$.

## The scalar threshold

For $h=2$ and $c\le4$, a spread of one or more requires $r\ge1$ and $l\le1$. In this range the extremal weights favor two successes and zero successes respectively. The spread for these particular weights only increases with $c$, and at $c=4$ it differs from one by
$$
 \frac{2p+8p^2}{1+4p^2}-\frac{2p}{1+4(1-p)^2}-1
 =\frac{(2p-1)^2(4p^2-4p-5)}{(4p^2+1)(4(1-p)^2+1)}\le0 .
$$
At $p=1/2$ the spread is one for $c=4$ only.

For $h=3$, $r\le2$ for $c\le4$ since at trial value 2 the right side is $3p+cp^3\le2$. A spread of at least one therefore requires $1\le r\le2$ and $0\le l\le1$. The necessary tilts are high on $S\ge2$ and on $S=0$ respectively (ties can be weighted either way). Their difference is
$$
 R(p,c)=\frac{3p+c(6p^2-3p^3)}{1+cp^2(3-2p)}
             -\frac{3p}{1+c(1-p)^3}.
$$
Even outside that range these are admissible tilts. Thus a spread at least one is possible exactly when $R\ge1$. The numerator of $R-1$ over the product of denominators is
$$
 P(p,c)=c^2(p^6-6p^5+12p^4-10p^3+3p^2)+c(3p^4-9p^2+6p-1)-1.
$$
It is negative for $c=0$, and at the endpoints $p=0,1/2$ for $0\le c<4$. At $c=309668/100000$ and $p=3711/10000$ it is positive. The first zero of the maximum on $[0,1/2]$ therefore occurs at an interior multiple root. Its discriminant in $p$ is
$$
 -46656 c^8(c+1)(c^3-3c^2-24c-1)(c^5-40c^3-16c^2+336c+16).
$$
There is exactly one zero in $0<c<4$, namely $c_*$; see [the exact check](threshold.py). The maximum spread is continuous and strictly increasing once positive, by the two extremal-mean equations and compactness in $p$. At $c_*$ the spread is one, and it is smaller below.

## From the local estimate to global convergence

Below either stated threshold we have $r-l\le\theta<1$ uniformly. Integrating log derivative differences on the paths gives output distance at most $\theta D$ for every edge. All images, even from singular trace-one PSD inputs, lie in the compact set of trace-one matrices of condition number at most $\kappa$: the unnormalized output on a unit vector is between 1 and $\kappa$ for trace-one inputs. The product of trace-one PSD spaces is compact convex and the map continuous, so Brouwer gives a fixed point. The bound implies uniqueness and geometric convergence after the first step.

At the threshold, if $D>0$ and one edge had output distance $D$, a fixed pair of test vectors attaining this distance would have log ratio with derivative exactly $D$ everywhere on $[0,1]$ after choosing their order. But the log ratio is real analytic along the paths for all real $t$, and bounded in absolute value by $\log\kappa$ since the input traces cancel. Such a derivative is impossible. Thus distinct points move strictly closer in the maximum metric (the graph is finite), even though there need not be a uniform factor below one. This gives uniqueness. Distances to the fixed point decrease to zero, since otherwise taking a convergent subsequence in the compact image would contradict strict decrease at its limit.

## Why this argument stops

For $c>c_*$ choose an interior $p$ giving $R>1$ (use monotonicity in $c$ of these two weighted means). Three identical binary inputs with odds $p/(1-p)$, perturbed by multiplying all odds by $e^t$, have maximum input speed one. A diagonal factor with the two specified tilts as rows for the fourth leg gives output log-odds speed $R$. It can be used on a star. Consequently this exact one-step metric bound cannot be improved just by bounding the derivative more carefully. A star still has a unique fixed point: once the leaves have updated, all outgoing center messages are determined.
