# The second angular harmonic

We use the notation of [the reduction](reduction.md) at zero probe. Fix $B$ and all field angles except those at two distinct sites $i,j$. Use complex parameters $z,w$ at those sites: multiply the Gibbs weight with these two field terms removed by
$$
 \exp(\operatorname{Re}(\bar z s_i+\bar w s_j)).
$$
Let $f(z,w)$ be the **normalized** expectation of $\bar s_i s_j$ for this weight. It is smooth in the real and imaginary coordinates on both planes. With $r=\beta h$, the conditional contribution of this ordered pair to the second moment of $D$ is
$$
 \int\!\!\int e^{2i(\phi-\psi)} f(re^{i\phi},re^{i\psi})
 \frac{d\phi}{2\pi}\frac{d\psi}{2\pi}.
$$
Normalization is inside the angular integrals.

## Disk identity

For any smooth function $g$ of one complex variable, with $\partial_{\bar z}=(\partial_x+i\partial_y)/2$,
$$
 \int e^{2i\phi}g(re^{i\phi})\,\frac{d\phi}{2\pi}
 =\frac1\pi\int_{|z|\le r} (1-|z|^2/r^2)\,\partial_{\bar z}^2 g(z)\,d^2z.
$$
After one integration by parts the right side is $(\pi r^2)^{-1}\int z\,\partial_{\bar z}g$. This is the boundary integral of $zg$ times the complex outward normal divided by $2\pi r^2$, as claimed. Use the conjugate derivative and weight $e^{-2i\phi}$ for the opposite harmonic. Each nonnegative disk kernel including $1/\pi$ has mass $r^2/2$. Thus the pair contribution in modulus is bounded by
$$
 \frac{r^4}{4}\sup_{|z|,|w|\le r}|\partial_{\bar z}^2\partial_w^2 f(z,w)|.
$$

## A bounded mixed derivative

Under the tilted measure at $z,w$,
$$
 \partial_{\bar z}^2\partial_w^2 f
 =2^{-4}\operatorname{cum}(\bar s_i s_j,s_i,s_i,\bar s_j,\bar s_j).
$$
Indeed differentiate the logarithm of the partition function with an extra linear source for the observable, once in that source and four times in the field coordinates. Each Wirtinger derivative inserts the corresponding spin or conjugate divided by two. Joint cumulants here are multilinear, without additional complex conjugation. Bounded variables justify the local generating function calculation.

For any five complex variables bounded in modulus by one, center each without changing the joint cumulant. Each centered variable has modulus at most two and second absolute moment at most one. The partition formula leaves the full centered moment minus the ten products of a centered pair moment and a centered triple moment. The full moment has modulus at most 8 by Cauchy–Schwarz on two factors and pointwise bounds on three. Each pair and triple moment has modulus at most 1 and 2 respectively by the same argument. Thus the cumulant has modulus at most 28. These estimates include repeated variables and apply to every tilt.

Consequently each distinct pair contributes at most $(7/16)r^4$ in modulus. Each diagonal term is one. After averaging all remaining fields, dividing the pair sum by $N^2$ gives
$$
 \mathbb E\langle |D|^2\rangle_0\le N^{-1}+(1-N^{-1})\tfrac7{16}(\beta h)^4.
$$
This calculation alone gives no decay at fixed nonzero $h$ as $N\to\infty$. It yields the weak-field result when combined with the [transverse estimate](torque.md).
