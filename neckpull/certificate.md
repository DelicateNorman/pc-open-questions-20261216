# How to certify force values without assuming the computed profile is correct

Use the [conformal half energy](model.md), $R=a^2\cosh^2t$. For a $C^1$, piecewise smooth trial $w$ starting at zero with positive slope, positive thereafter, at most one and identically one past a finite point, put
$$
 A=\int_0^\infty (w'^2/2+R V(w))dt,\quad
 C=c_1/4,\quad
 B=\int_0^\infty\frac{(w''+R f(w))^2}{16 C R w^2}\,dt.
$$
Then $A-B\le E\le A$. In fact for the true minimizer $v$ the potential inequality in the squared field gives
$$
 V(v)-V(w)\ge -\frac{f(w)}{2w}(v^2-w^2)+C(v^2-w^2)^2.
$$
For the kinetic energy, subtract
$\frac12 w'((v^2-w^2)/w)'$ from $(v'^2-w'^2)/2$ to get the nonnegative $(v'-vw'/w)^2/2$. Integrate by parts (the boundary term at zero vanishes since both profiles vanish linearly). Completing the square in $v^2-w^2$ proves the lower bound. No comparison principle for collocation errors is required.

The half energy is concave as a function of $\lambda=a^2$, being the infimum of affine functions in the conformal coordinate with the same admissible set. Thus for $0<d<a$
$$
 \frac{2a(E(a+d)-E(a))}{d(2a+d)}\le P(a)\le
 \frac{2a(E(a)-E(a-d))}{d(2a-d)} .
$$
Use the energy endpoints with the signs of their coefficients. This proves bounds for the infinite problem even though the *trial* has a constant tail.

## What verify.py checks

1. The grid in $t$ has step $h=1/n$. Knot values and **scaled** slopes $h w'$ are integers in units $2^{-44}$. Use Hermite cubics in $\tau\in[0,1]$. The first scaled slope is taken as $(3x_1-d_1)/2$ in these units (floor in the stored field), which makes $w''(0)=0$. Nonnegative slopes and the sum bound by three times the rise ensure ordered Bézier control points. On the first cell the adjusted slope also satisfies that bound because $d_1<3x_1$. The final value and slope match the constant tail.
2. For each cell bound the integral of $e=w'^2/2+R V(w)$ by the midpoint contribution plus $h^3/24$ times a range enclosure of
$$
 e''=w''^2+w'w'''+(4R-2a^2)V-2R'f w'-R(f' w'^2+f w'').
$$
Here derivatives in $t$ are taken from within the cell, with $f'$ denoting the field derivative. This follows by Taylor expansion about the midpoint, integrating both signs of the displacement.
3. Enclose $w''+R f$ from its midpoint and a range of $w'''+R'f+Rf'w'$. Divide by the interval from the left to right value of $w$. On the first cell instead write $w=b_1\tau+b_3\tau^3$; then $w''/w=6b_3/(h^2(b_1+b_3\tau^2))$ and $f(w)/w$ lies between $1-w^2$ and 1. Bound $B$ above by cell lengths times upper bounds.
4. All these checks are with Arb balls, including rational parameters and transcendental functions. Inconclusive or nonfinite data must not certify a claim. SciPy just proposes knot data. The module's **confirm** accepts a claim row and three candidate profiles, with no need to import the generator. Its strict comparisons are against the stated open interval. Run with assertions enabled.

To refute a single decreasing-then-increasing curve, it suffices to find a strictly higher middle value than both flanking ones at a common $m$. A list of such disjoint interval claims can be tested here. Finding a lower middle value, as in the supplied examples, is a consistency check only. Neither these intervals nor a failed certificate resolve the global question.
