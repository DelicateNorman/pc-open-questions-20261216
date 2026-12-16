# The leading coefficient at large winding

Using [the question's conventions](statement.md), we obtain
$$
\lim_{n\to\infty}\frac{I_n}{n^2}
=1-\frac{\sqrt3}{2}+\log\frac{2+\sqrt3}{2}.
$$
Here is a proof independent of the finite integer counts and of the sharp disk counting inequality. We use only the coordinates, Fourier reduction and exterior estimates from [§§1–3](bound.md), together with the ordinary Dirichlet Weyl law in the disk.

## Profile convergence

On every compact $s$ interval,
$$
g(s)^2\ \longrightarrow\ (1-e^{-2s})_+ .
$$
The lower limit follows at $s>0$ by letting $b=(4/n^2)^{1/3}$ in the barrier and is trivial elsewhere. For the upper limit, suppose the square exceeds the right side by a fixed $\epsilon>0$ at a fixed point along a subsequence. By monotonicity of the profile and continuity of the proposed limit there is a right interval of fixed positive length on which the excess is at least $\epsilon/2$. Then $g''=n^2x^2(g^2-1+e^{-2s})g$ is bounded below by a positive constant times $n^2$ on that interval. Since $g'\ge0$ and $g<1$ this is impossible. Convergence is uniform by monotonicity in $s$ and continuity of the limit (apply a finite mesh argument). No convergence rate or fixed-degree far-field expansion is used.

## Squeezing the index

Cut at $x=1,2$. The core $x<1$ with free trace in the retained modes contributes at most $n^2/2+o(n^2)$ by the disk comparison of §3: the cost of traces is $O(n)$ and the scalar Dirichlet count below 1 in a disk of radius $n$ is $n^2/4+o(n^2)$. Conversely, inside $x<1-\delta$ with fixed $0<\delta<1$, the original real two-component form is bounded above by two scalar forms with potential $-1+3f(n(1-\delta))^2=-1+o(1)$. Dirichlet functions there extend by zero, giving at least $(1-\delta)^2n^2/2+o(n^2)$ negative directions. These tests need no angular truncation. They can be added to annular Dirichlet tests by disjoint support. The outer ray $x>2$ costs $O(n)$ by §3.

On $0\le s\le\log 2$ the potential matrix $B$ converges uniformly for $0\le t\le2$ to the matrix obtained by setting $x^2g^2=y$. Its ordered eigenvalues are
$$
\lambda_\pm=t^2+y\pm\sqrt{y^2+4t^2}.
$$
Divide the $s$ interval into a fixed number of subintervals. For any $\eta>0$, take the mesh sufficiently fine and then $n$ sufficiently large so that in each interval the matrix is bracketed by its limiting left endpoint value plus or minus $\eta I$. This uses the uniform operator norm, so no eigenvector regularity or separation is needed.

Use Dirichlet conditions and the higher potential for the lower count, free traces and the lower potential for the upper count. For either boundary condition on length $h$ with frozen eigenvalue $\lambda$, the scalar count differs from $nh\sqrt{(-\lambda)_+}/\pi$ by at most one, including at zero. Summing this error for fixed mesh costs $O(n)$. Divide by $n^2$, let $n\to\infty$ (Riemann sums in $m/n$ with two real copies), then let the mesh and $\eta$ tend to zero. The positive-part square root is uniformly continuous on bounded intervals. Since $\lambda_+\ge0$, letting $\delta\downarrow0$ yields
$$
\lim\frac{I_n}{n^2}
=\frac12+\frac2\pi\int_0^{\log 2} ds\int_0^2
\sqrt{\left(\sqrt{y^2+4t^2}-y-t^2\right)_+}\,dt .
$$

## Phase area

The inner integral is the first-quadrant area in $(t,p)$ defined by
$$
p^2+t^2+y<\sqrt{y^2+4t^2}.
$$
In polar coordinates $t=R\cos\phi$, squaring and dividing by $R^2$ away from zero gives $R^2<4\cos^2\phi-2y$. This already enforces $t\le2$. For each $\phi$ the upper limit in $s$ is $\tfrac12\log A$, where $A=1+2\cos^2\phi=2+\cos(2\phi)$. Thus the extra term beyond $1/2$ is
$$
\frac1\pi\int_0^{\pi/2}(A\log A-A+1)\,d\phi .
$$
Put $a=2-\sqrt3$, $d=(2+\sqrt3)/2$. Then $A=d|1+ae^{2i\phi}|^2$. By the absolutely convergent expansion of the logarithm, $\log A$ has constant term $\log d$ and first cosine coefficient $2a$ in $2\phi$. Orthogonality gives the extra term $(2\log d+a-1)/2$, as claimed.

[controls.py](controls.py) evaluates the closed form in ball arithmetic and integrates the two-variable formula directly, rationalizing the radical difference. The latter is a floating-point cross-check, not part of the proof. The leading coefficient is about $0.75778531258$. The limit does not supply an effective threshold for strict inequality; that is the purpose of the [separate bound](bound.md).
