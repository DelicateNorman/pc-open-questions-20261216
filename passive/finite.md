# No preassigned finite Taylor order suffices

Fix any nonnegative integer $J$. There are two **distinct nonradial nontrapping** speeds arbitrarily close to one, and the **same** nonnegative nonzero smooth initial pressure $f$, for which all coefficients through degree $J$ of $U(z)|_{\partial B}$ agree as functions on the entire sphere. Here $U$ is the Laplace transform divided by $z$ as in [continuation.md](continuation.md). Nevertheless the full traces are different by the [layer result](layers.md). This proves no nonuniqueness for the original full data.

Choose $f$ radial and supported in $|x|<1/5$. Choose a smooth radial bump $\beta$ supported in $1/3\le r\le2/3$ and positive on the open annulus. For $y$ on the real sphere $S^m$ put
$$
 n_y=1+\epsilon q_y,\qquad
 q_y=\beta(r)(1+\omega_3/2)\sum_{i=0}^m y_i r^i,\qquad x=r\omega,\qquad c_y=n_y^{-1/2}.
$$
Here $m$ will be finite and fixed before taking $\epsilon>0$ small. For all $y$, $n_y$ is positive for sufficiently small common $\epsilon$, and $c_y$ approaches one uniformly in any fixed finite list of smooth norms. To see nontrapping, use $H=c_y^2|\xi|^2/2$. Along its rays
$$
 \frac{d}{dt}(x\cdot\xi)=(c_y^2-x\cdot\nabla c_y^2/2)|\xi|^2
$$
is bounded below by a positive constant on each positive energy surface, uniformly in $y$, by the small $C^1$ perturbation on a fixed compact set. The covector is bounded there, so the rays escape in both time directions.

Expand $G_z=\sum_{j\ge0}z^j G_j$ and $U_y=\sum_{j\ge0}z^j A_j(y)$ using the convergent expansions near zero. Since $n_y f=f$,
$$
 A_j(y)=G_j f-\epsilon\sum_{l+k=j-2} G_l(q_y A_k(y)).
$$
Every $G_l$ has rotation invariant kernel and preserves each spherical harmonic degree (the integration domain is a ball). The same holds upon taking a trace at radius one. Multiplication by $q_y$ preserves axial symmetry and increases the highest degree by at most one. By induction the trace at order $j$ is a real zonal polynomial of degree at most $\lfloor j/2\rfloor$ in $\omega_3$. Its coefficients depend continuously on $y$.

Take $m=\sum_{j=0}^J(1+\lfloor j/2\rfloor)$. Listing those coefficients, including zeros and constants, gives a continuous map $S^m\to\mathbb R^m$. Borsuk–Ulam supplies $y,-y$ with identical lists. The polynomial is not identically zero, so the speeds differ. Neither profile is radial about any point: the support of the contrast with one is the whole closed annulus centered at zero, which fixes the possible center, and its angular factor is nonconstant.

Outside the last interior radial root of the polynomial, or throughout the annulus if there is no root, interchange the indices to make $n_y-n_{-y}$ positive. Two nested spheres strictly inside this outer sign interval give a transition layer separated from all negative contrast, with a positive minimum on the cutoff gradient support. Thus the full-data observations differ, despite equality of the finite Taylor data. The construction can also use arbitrarily many angular modes by replacing the positive linear factor with a strictly positive zonal polynomial of higher degree and increasing the dimension count accordingly.
