# Compression on two supporting lines

**Claim for review.** Let a sequence of finite designs as in [the question](statement.md) have stationary laws converging weakly to $\mu$. Suppose $\mu$ is carried by the union of two supporting lines of $P$. Then a finite design in $P$ has the same first and second moments as $\mu$. One can use sites in the support of $\mu$ itself. The conclusion concerns moments, not reproduction of the law. There is no uniform bound on the size of our construction asserted here.

We use two ingredients: an ordered description by [pairs of sites](pairs.md), and [finite replacement on a parameter interval](replacement.md). The argument works also for a compact convex body with interior origin. The use of supporting lines and only two of them matters.

## Preliminary facts

Write $\Lambda=\operatorname{diag}(1,\rho)$. The force identities imply $\mathbb E x=0$ by summation; symmetry of the mixed Dirichlet form gives $\mathbb E uv=\rho\mathbb E uv=0$ (that is, the mixed moment vanishes). These equalities pass to the limit. A single supporting line cannot carry the law.

Let $z=Bx+c$ be any invertible affine change of coordinates. Write
$$
 F(z)=B\Lambda B^{-1}(z-c).
$$
In these coordinates the force required per unit mass is $F$. We keep the name $\mu$ for the transported measure. For any globally Lipschitz monotone vector field $U$,
$$
 \int F(z)\cdot U(z)\,d\mu(z)\ \ge 0 .
$$
Indeed before taking the limit this is the sum over unordered pairs of $J_{ij}(z_i-z_j)\cdot (U(z_i)-U(z_j))$. In particular transformed coordinates need not be orthogonal. We can also test constants and infinitesimal rotations and their negatives, giving zero total load and torque.

As in [1, Lemma 6.1], a Lipschitz monotone field given just on the compact support also suffices. Add $\epsilon z$ for $\epsilon>0$ to make it strongly monotone. For the modified field $W$, the map $z\mapsto z-\delta W(z)$ is nonexpansive for sufficiently small $\delta>0$ by expanding squared distances. Extend by Kirszbraun's theorem, subtract the extended map from the identity and divide by $\delta$. This is globally Lipschitz and monotone. Let $\epsilon\downarrow0$. In particular if the support is finite, these inequalities already give a finite design: the dual cone of the finitely generated cone of edge loads consists exactly of monotone assignments, all of which are Lipschitz on a finite set. Apply finite-dimensional separation and invert the affine change of coordinates. We henceforth assume infinite support.

## From the ordered representation to a design

The [pair construction](pairs.md) organizes the measure into an interval of paired sites plus finitely many extra atoms. Each pair has a single positive connecting conductance per unit parameter and two positive masses. Its remaining loads after subtracting that edge are along the two respective lines. The two scalar remainders, in the indicated increasing coordinate directions, are denoted by $R_1,R_2$. Extra atoms are ordered before or after the interval. The cumulative remainders, including the initial extra atoms, are nonpositive on the interval in both coordinates and vanish after all atoms. A corner atom can supply both components, counted just once in the mass.

Here and below the cumulative remainder vector is the **sum of the required loads** of the initial portion of the list, in the basis of the two lines in the intersecting case. In the parallel case the sum of the two remainders is the horizontal component of that load; each complete pair already has zero net transverse load. This follows by cancellation of both ends of every cross edge.

If both cumulative remainders vanished at an interior parameter, the prefix and suffix would each have zero total force, hence barycentre $c$ since the linear part of $F$ is invertible. In the intersecting coordinates the two lines are the nonnegative axes, $c=(1,1)$. For each portion let $a,b$ be its two conditional mean positive coordinates on the axes, excluding the corner. Both means exist and are positive as each portion contains pairs. Its fraction of mass at the corner is
$$
 1-1/a-1/b.
$$
Both means for the prefix are at most those for the suffix by ordering. The corner is initial, so the suffix has corner fraction zero. This forces equal means and no corner mass. In the parallel coordinates the levels are zero and one; both portions have the same fractions on them, determined by the vertical coordinate of $c$. Their horizontal means on each level are ordered, and the weighted averages coincide, so again the respective means agree. In either case ordered portions with equal means must be at identical single coordinates on each line. This contradicts infinite support.

Apply [finite replacement](replacement.md) to the interval of pairs, using the endpoint verification at the end of [pairs.md](pairs.md) (including the strict-slack variant). Include in $G$ the sums over the two sites of their mass densities times each monomial of degree at most two in the original coordinates. These data are integrable since the body is bounded. Use only parameter points with finite positive masses and edge conductance and both sites in the original support. Retain the initial and final extras. Scale each selected pair's two masses and cross conductance by its replacement weight and merge equal sites.

On each ordered line, write $r_i$ for its residual scalar force totals and $z_i$ for the strictly increasing line coordinates, including a corner endpoint if present. The assembly preserved all needed signs: prefixes end at pair cuts or in the unchanged extras, and ties are merged. Add between consecutive sites the conductance
$$
 -\frac{\sum_{j\le i}r_j}{z_{i+1}-z_i}\ge0 .
$$
This gives the prescribed remaining forces by telescoping, including both components at a shared corner. The resulting finite system has positive masses, the original normalization and moments, and all required force balances. Undo the affine map. This proves the claim.
