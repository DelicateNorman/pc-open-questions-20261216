# Determination at the onset threshold and an explicit extension above it

This sufficient condition for the full-history question requires neither a pointwise bound on the velocity gradient nor regular isotherms. Use [the same equations](transport.md), but take **probability** area measure in every norm and integral of this note. Set
$$
\vartheta=\theta/\gamma,\quad a=\beta\gamma,\quad c=\nu+\mu,\quad
\lambda=a/c,\quad C=1+\sqrt2\,\pi,
\quad K=\frac1\nu+\frac{a}{c^2\kappa}.
$$
Let $M$ be the lower limit of the backward time averages of $\|\vartheta(t)\|_2^2$ over $[-T,0]$ as $T\to\infty$; the norm here is spatial $L^2$. Define
$$
d_*=\min_{y\ge1}(\nu y+\mu/y)
=\begin{cases}c&\mu\le\nu,\\2\sqrt{\mu\nu}&\mu>\nu.\end{cases}
$$

**Theorem.** Two complete uniformly $H^2$-bounded solutions sharing $\theta$ have identical velocities if
$$
C^2 K\,a\,(a/c-\kappa)_+\,M<d_*^2 . \tag{1}
$$
In particular this holds for all such solutions at $a\le c\kappa$, **including equality regardless of amplitude**. For any prescribed finite upper bound on $M$, it applies on a nonzero interval above $c\kappa$ by continuity.

## Controlling the part of the velocity not predicted by temperature

Take one of the velocities $u$ and put $r=u-\lambda\vartheta e_z$, not necessarily solenoidal. Test the velocity equation against $u$, and the scaled heat equation against $a\vartheta$. With $E=\|u\|_2^2+a\|\vartheta\|_2^2$, the result after completing a square is
$$
\frac12 E'+D=a(a/c-\kappa)\|\vartheta\|_2^2,
$$
where
$$
D=\nu(\|\nabla u\|_2^2-\|u\|_2^2)
+a\kappa(\|\nabla\vartheta\|_2^2-\|\vartheta\|_2^2)
+c\|r\|_2^2 .
$$

Mean zero makes $D\ge0$. In each nonzero mode $k$,
$$
|\widehat r_k|^2\le K(\nu|\widehat u_k|^2+a\kappa|\widehat\vartheta_k|^2)
$$
by Cauchy–Schwarz. Multiply this by $|k|^2-1$, add $|\widehat r_k|^2\le Kc|\widehat r_k|^2$ and sum to get $\|\nabla r\|_2^2\le K D$, including the lowest modes. Thus for each fixed $t$ the averages of $\|\nabla r\|_2^2$ on $[-T,t]$ have limsup at most $K a(a/c-\kappa)_+ M$ **along a subsequence realizing $M$**, since $E$ stays bounded. This subsequence works for every fixed end time.

## Using the constraint

Write $w=u-\widetilde u$. The two heat equations imply $w\cdot\nabla\vartheta=w_z$. Testing the momentum difference, with transport by $\widetilde u$, gives
$$
\frac12(\|w\|_2^2)' +\nu\|\nabla w\|_2^2+\mu\|w\|_2^2+\lambda\|w_z\|_2^2
=-\int w\cdot((w\cdot\nabla)r).
$$
Indeed the part that was subtracted from $u$ contributes exactly $+\lambda\int w_z^2$ on the left. This sign depends on matching the **exact** temperature equations; simply replacing the observed temperature in a velocity solver does not enforce the constraint.

For a mean-zero vector field on this square, $\|w\|_4^2\le C\|w\|_2\|\nabla w\|_2$. To check the normalization, on each horizontal line $|w|^2$ is bounded by its line average plus half its total variation, thus by the line average of $|w|^2+2\pi|w||\partial_x w|$. Use the analogous vertical estimate as the other factor of $|w|^4$ and integrate.

Taking the square root, applying the arithmetic-geometric mean inequality and Cauchy–Schwarz gives $\|w\|_2^2+\sqrt2\,\pi\|w\|_2\|\nabla w\|_2$ as an upper bound on $\|w\|_4^2$. Poincaré gives the claimed form.

If $w(t)\ne0$, forward uniqueness for the difference excludes a zero at any earlier time. Put $y=\|\nabla w\|_2/\|w\|_2\ge1$. Hölder and the preceding inequality yield
$$
(\log\|w\|_2)'\le-\nu y^2-\mu+C y\|\nabla r\|_2 .
$$
Average over $[-T,t]$ with brackets for time averages and put $Y=\langle y^2\rangle^{1/2}$. The right side averages to at most
$$
Y\left(-d_*+C\langle\|\nabla r\|_2^2\rangle^{1/2}\right)
$$
by Cauchy–Schwarz and $Y\ge1$. By (1) this is bounded above by a strictly negative constant along the chosen subsequence. Integrating and using the uniform upper bound on $\|w(-T)\|_2$ contradicts $\|w(t)\|_2>0$.

## Threshold and endpoints

For each positive integer $n$, take $\vartheta=B\sin(nx)$, $u=\kappa n^2\vartheta e_z$. Both nonlinearities vanish and this is a steady solution of arbitrary amplitude precisely at $a=\kappa n^2(\nu n^2+\mu)$ for $B\ne0$. Thus the first threshold $a=c\kappa$ includes nontrivial states. It is also the first loss of linear stability of conduction: below it the energy identity is strictly dissipative, and on the $n=1$ vertical-flow subspace the linear evolution matrix for $(u_z,\vartheta)$ has diagonal $(-c,-\kappa)$ and off-diagonal $(a,1)$, hence a positive eigenvalue above it. Growth of that solution disqualifies it as a complete bounded example. The threshold describes onset, not a proposed sharp uniqueness threshold. Neither equality in (1) nor failure of (1) implies nonuniqueness.
