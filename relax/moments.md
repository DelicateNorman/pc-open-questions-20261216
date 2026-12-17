# If the moment bound is exact, a finite chain attains it

As in [1, §2], let $R(P)$ maximize $\min(\mathbb E u^2,\mathbb E v^2)$ over all probability laws on the polygon with $\mathbb E u=\mathbb E v=\mathbb E uv=0$. These are necessary conditions for the [design problem](statement.md). We claim that if $s_W(P,\rho)=R(P)$, finite attainment follows, even if optimality allows an interval of contacts.

For some $\alpha\in[0,1]$ and real $l_1,l_2,l_3$ one has
$$
 H(u,v)=\alpha u^2+(1-\alpha)v^2+l_1u+l_2v+l_3 uv\le R(P)\quad\text{on }P.
$$
Indeed, on the compact convex set of the two second moments with the three constraints imposed, separate the set from the open quadrant strictly above $(R,R)$ in both coordinates. The separating normal must be nonnegative, and can be normalized to sum to one. For the weighted objective take its maximal possible expectation at each value of $(\mathbb E u,\mathbb E v,\mathbb E uv)$. This is a finite concave function on its domain; the latter contains zero in its interior. Otherwise a nonzero linear combination of $u,v,uv$ would be nonnegative throughout a neighborhood of the origin, impossible first on the axes and then by sign changes in the quadrants. Thus there is a supergradient at zero; using the resulting affine upper bound on point masses gives the assertion.

Take a weak limit of stationary laws of a maximizing sequence. The moment hypothesis gives $\int H=R(P)$, so the law is supported on $\{H=R(P)\}$. The contact set lies on the boundary since the Laplacian of $H$ is 2. On any side without an identically saturated restriction there are at most two contacts. Finite contact sets are already covered by [1, Theorem A.2] or the finite-support argument in [two.md](two.md).

If some whole side is saturated, the nonzero polynomial $R(P)-H$ factors into the nonnegative affine slack of that side times another affine function. The latter is nonnegative in the interior and hence throughout the polygon. Consequently the contact set lies on at most two supporting lines. A single line could not carry a centred probability here. Apply [the two-line result](two.md), which preserves the moments exactly.

In particular a polygonal counterexample to finite attainment must have a strict gap to the moment bound. A strict gap alone does not imply nonattainment: [1, Theorem 8.3] gives a polygon where finite attainment persists below the bound. We do not assume that equality to $R(P)$ is decidable for arbitrary inputs.
