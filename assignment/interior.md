# What the representation gives in the interior

Work on the unit disk $D$. Use the [finite law](law.md), sampling the sites and masses independently. Write $\lambda$ for uniform probability on $D$, $N=n+1$, $\nu=\sum_{i=0}^n m_i\delta_{x_i}$, and
$$
R=\max_{i}\ \max_{y\in C_i}|y-x_i|.
$$
The map $S$ sending almost every $y$ to the site winning its cell transports $\lambda$ to $\nu$ optimally for squared cost. Indeed the cost plus a site-dependent offset is minimized pointwise and the integral of that offset is the same for all couplings. We show
$$
\mathbb E R^4\ \le\ C\frac{1+\log N}{N}.
$$
In particular, *all* positive-conductance edges, not only the sampled tree edges, have length at most $2R$ by taking a common interface point.

## Weighted empirical transport cost

Use a Lipschitz map sending the unit square with area measure to the uniform disk. First scale to $[-1,1]^2$. On the sector $x\ge |y|$ take radius $x$ and angle $\pi y/(4x)$ and extend by quarter turns, mapping the origin to zero. The formulas agree on the sector boundaries, have bounded derivatives within each sector and Jacobian magnitude $\pi/4$ there. It therefore suffices, up to a fixed multiplier in squared Wasserstein distance, to use independent uniform square sites $z_i$ and the same independent masses.

Let $\sigma=\sum_i m_i\delta_{z_i}$ and $f$ its Neumann heat smoothing on the unit square at time $t=1/N$, with generator $\Delta$. The reflected Brownian coupling obtained by folding the two coordinates of a Gaussian increment gives $W_2^2(\sigma,f\,dx)\le4t$. For the other leg let $-\Delta u=f-1$ with Neumann boundary condition and zero mean. Then
$$
W_2^2(dx,f\,dx)\le4\int|\nabla u|^2 dx .
$$
In fact for $s\in[0,1]$ take density $\rho_s=(1-s)^2+(1-(1-s)^2)f$ and current $2(1-s)\nabla u$. The continuity equation holds with zero normal flux. The flow of current divided by density transports the initial density along this path. Cauchy–Schwarz along its trajectories bounds mean squared displacement by the integrated squared current divided by density, at most the displayed right side since $\rho_s\ge (1-s)^2$. The heat-smoothed density is strictly positive and smooth for each fixed realization; no uniform lower bound on $f$ is required.

For each nonconstant normalized cosine eigenfunction $e_k$ with eigenvalue $\pi^2|k|^2$ of $-\Delta$, $k\in\mathbb Z_{\ge0}^2\setminus\{0\}$, independence and the simplex moment formula give
$$
\mathbb E|\sigma(e_k)|^2=\mathbb E\sum_i m_i^2=\frac{2}{N+1}.
$$
Consequently
$$
\mathbb E\int|\nabla u|^2 dx =
\frac{2}{N+1}\sum_{k\ne0}\frac{\exp(-2\pi^2 |k|^2/N)}{\pi^2 |k|^2}
=O((1+\log N)/N).
$$
Group into dyadic annuli up to $\sqrt N$ and use exponential suppression beyond. The squared triangle inequality with factor two and the disk map give this same order of upper bound for $\mathbb E W_2^2(\lambda,\nu)$.

## Passing from mean cost to all cells

The cell inequalities imply $(y-z)\cdot(x_i-x_j)\ge0$ for every $y\in C_i,z\in C_j$, including ties. Choose $i,y$ attaining $R$, set $a=(y+x_i)/2$, and take $z\in D$ within $R/8$ of $a$. Then
$$
(y-z)\cdot(x_i-z)=|z-a|^2-R^2/4\le -15R^2/64,\qquad |y-z|\le5R/8 .
$$
Hence $|S(z)-z|\ge R/8$ almost everywhere there. The intersection contains a disk of radius $R/16$ centered at $(1-R/16)a$. Integrating squared displacement gives $W_2^2(\lambda,\nu)\ge R^4/(16^2\,8^2)$. This proves the claim without requiring a lower bound on any individual cell mass.

## Interior harmonic convergence, using [3]

Here is a consequence of Basok, Chelkak, Laslier and Russkikh [3, §§1.2–1.5, Theorem 1] for the **conductance network**, not for the tree sampled from it. In any fixed smaller disk compactly contained in $D$, solve the discrete Dirichlet problem on the bulk component with boundary values sampled from a continuous function defined near the smaller circle, using the exterior neighbor convention of [3, §1.5]. The discrete solutions converge uniformly at interior vertices in probability to the ordinary harmonic extension.

To check applicability, first take any deterministic sequence of generic realizations with $R\to0$. Extend the power cells to the plane without clipping, using the same heights. All sites have positive cells. Lower faces of the convex hull of $(x_i,h_i)$ project to a regular triangulation of the site hull: a supporting plane of slope $y$ meets exactly the sites maximizing $x_i\cdot y-h_i$. Four-way ties anywhere are absent almost surely because the heights have a density conditional on the sites. The site hull covers every compact subdisk eventually, since the sites are an $R$-net by the cell definition and hence their support function is at least $1-R$ in every unit direction.

On interior edges of this full triangulation use the full interface length divided by site distance; assign arbitrary positive weights to hull edges. For each interior site, the full cell is a bounded polygon. Its outward normals along interfaces point in the directions $x_j-x_i$; summing length times normal gives zero. This is exactly harmonic balance at the site. The lower convex piecewise affine interpolation $\Phi$ of the heights is the Maxwell–Cremona potential: the gradients on the two faces are the two endpoints of the dual segment, whose difference from right to left is the vector $x_j-x_i$ rotated counterclockwise by $90^\circ$ and multiplied by its conductance. Thus no assertion that every primal edge crosses its dual segment is needed.

At a site more than $R$ from the disk boundary the full cell is already inside $D$. Otherwise, convexity and positive clipped area would force a clipped point on the circle farther than $R$ from the site. Such a site is not on the hull and its entire conductance row is unchanged by clipping. Hence both networks give identical Dirichlet problems in the smaller disk for small $R$.

Finally set $U(y)=\max_i(x_i\cdot y-h_i)$, choosing the common height constant so $U(0)=0$. On the disk its gradients are within $R$ of $y$, so $|U(y)-|y|^2/2|\le R$ by integrating along radii (choose either active gradient on a tie segment). For $x$ in a fixed compact subdisk, maximizing $x\cdot y-U(y)$ over the closed disk puts the maximizer strictly inside for small $R$: comparison with $y=x$ gives $|y-x|^2/2\le2R$. By concavity this is then the unrestricted maximum, equal to $\Phi(x)$ by convex duality. Thus $\Phi$ differs from $|x|^2/2$ by at most $R$ on the subdisk. Its midpoint second differences there differ from $|x-x'|^2/4$ by at most $4R$, verifying (CONV) of [3] above scale $O(\sqrt R)$.

Use nested subdisks so the Dirichlet domain lies strictly inside the region of convergence of potentials. The limit operator of [3] for this quadratic potential is $-\Delta$. Their deterministic theorem applies, and the moment bound above passes the conclusion to convergence in probability by the subsequence principle. This argument does not control reflection at the original boundary, the geometry of loop erasure at small scales, or the number of edges in the erased path.
