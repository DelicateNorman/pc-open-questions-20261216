# An exact random-environment representation

An accompanying result for review. Use the first (free) construction of [1] in the [statement](statement.md). Work conditionally on $n+1$ distinct fixed planar sites $x_0,\ldots,x_n$, no three collinear, and take $n$ independent uniform samples $y_1,\ldots,y_n$ in a disk or square $D$ of area $V$. A continuous random site sample satisfies these conditions almost surely. The example with three sites at square corners works too.

**Claim.** The following is another sampler for the projected tree, conditional on the sites.

1. Draw $m=(m_0,\ldots,m_n)$ uniformly on the mass simplex (Dirichlet with all parameters one), independently of the sites.
2. Choose heights $h_i$, normalized by $h_0=0$, for which the cells
$$
C_i=\{y\in\overline D:x_i\cdot y-h_i=\max_j(x_j\cdot y-h_j)\}
$$
have area fractions $m_i$. Equivalently these are quadratic Laguerre cells with costs $\frac12|x_i-y|^2+h_i-\frac12|x_i|^2$.
3. Join neighboring sites with conductances
$$
c_{ij}=\frac{\operatorname{length}(C_i\cap C_j)}{|x_i-x_j|},
$$
omitting zero lengths. Conditional on this environment, sample the tree $T$ with probability proportional to $\prod_{ij\in T} c_{ij}$. These weights need not give equal probabilities to all finite trees.

## Which assignments are encoded by an interface?

Replace the squared cost by $w_{ij}=-x_i\cdot y_j$. This removes a constant per row and per column and rescales by a positive constant. In each deletion problem the set of participating rows is fixed, so all optimal bijections are unchanged. Use these **modified** costs when computing the best cost $d_i$ after deleting site $i$, and put $h_i=d_i-d_0$.

For a fixed column $j$, duplicate it and solve the resulting square problem. The optimal cost is $\min_i(d_i+w_{ij})$, according to which row takes the duplicate. Almost surely the only ambiguity is exchange of the two copies. Indeed two assignments with different sets of rows for the columns differ nontrivially on at least one unduplicated column; equality of costs is then a proper linear constraint on the samples. Thus exactly two rows minimize $h_i+w_{ij}$.

Join these rows by one edge labeled $j$. No cycle is possible: summing the height differences around any fixed cycle would impose a nontrivial linear equality involving distinct independent $y_j$ and nonzero site differences. This also excludes double edges. There are $n$ edges so this is a tree. Each $y_j$ lies in the interior of $D$ with only the two indicated sites tied. Both corresponding cells have positive area, since locally the tie line separates their two strict regions. Every site is incident to the tree.

Conversely, given such ties forming a tree, root it at any deleted row and assign every column to the endpoint **away** from the root. Each nonroot row then occurs once, and all adjusted costs are column minima. This minimizes the original deletion objective because the sum of the participating heights is fixed. Uniqueness follows even directly: assignment along the tree is forced by removing nonroot leaves. As the root ranges over the sites, both endpoints of every edge occur, proving that this is exactly the projected tree. Moreover the modified optimal cost on deleting $i$ equals
$$
\sum_j\min_a(w_{aj}+h_a)-\sum_a h_a+h_i.
$$
So the ties recover precisely the normalized heights above, not just some feasible dual point.

## Changing variables

For a fixed labeled tree, orient its edges arbitrarily. On $e=(a,b)$ put $d=x_b-x_a$, and parametrize the sample on the tie line by
$$
y_e=\frac{h_b-h_a}{|d|^2}\,d+t_e Jd,\qquad J(u,v)=(-v,u).
$$
The map from the $n$ free heights to their edge differences has absolute determinant one by leaf elimination. On each edge the two vectors $d/|d|^2,Jd$ also have determinant one. Thus the map $(h,t)\mapsto(y_1,\ldots,y_n)$ has absolute determinant one. At fixed heights the admissible intervals for the $t_e$ are independent and their lengths are $c_e$. Endpoints have measure zero. Every admissible point with strict two-way ties realizes the indicated tree by the preceding argument. Conversely almost every sample is obtained uniquely; the column labels can be assigned to a specified unlabelled edge set in $n!$ ways. Here the sites themselves retain their labels.

Consequently on the positive-cell domain, for every spanning tree $T$,
$$
\Pr(T, h\in dh\mid X)=\frac{n!}{V^n}\prod_{e\in T}c_e\,dh_1\cdots dh_n .
$$
In particular the conditional tree law follows already at this stage.

## Why the masses are uniform

For $m_i=|C_i|/V$, the matrix of derivatives with respect to all heights is the **negative** graph Laplacian with conductances $c_{ij}/V$. This is the flat-cost case of [4, Theorem 1.3, Eq. (1.8)]. Increasing $h_j$ for $j\ne i$ expands cell $i$ across the shared edge at normal speed $1/|x_j-x_i|$; the diagonal follows by common-shift invariance. For clarity one may compute the partial derivative by slicing perpendicular to $x_j-x_i$ in the intersection of all the other inequalities of cell $i$ with the domain. Section lengths are continuous at the moving line unless the line coincides with a full boundary segment of the fixed intersection. Coincidence with a third site's constraint is excluded by noncollinearity, and with a square side by positivity of both cells. The lengths vary continuously on the positive-cell domain by dominated convergence along each line. The adjacency graph is connected by joining generic interior points with paths avoiding the finite set of vertices. This makes the reduced derivative strictly negative definite.

The positive-cell height domain is open and convex: strict interior witnesses for each cell interpolate along a segment of heights. The map to $(m_1,\ldots,m_n)$ is injective by integrating the negative definite derivative on any such segment. For surjectivity, for given positive target masses summing to one minimize
$$
\frac1V\int_D \max_i(x_i\cdot y-h_i)\,dy+\sum_i m_i h_i,\qquad h_0=0 .
$$
This is coercive: up to a fixed additive constant it is at least $\sum_i m_i(h_i-\min h)$, which controls the range of the heights. Ties have area zero, so the first-order equations are just the prescribed masses. The reduced mass map is therefore a diffeomorphism onto the open simplex.

By the weighted matrix-tree theorem the absolute Jacobian of this map is
$$
V^{-n}\sum_T\prod_{e\in T}c_e .
$$
This cancels the sum in the height density, leaving the constant $n!$ in mass coordinates. The simplex has volume $1/n!$. The calculation is conditional on the sites and the answer for the mass law does not depend on them.

## Independent square control

For sites $A=(0,0),B=(1,0),C=(0,1)$ in the unit square, write $(h_B,h_C)=(b,c)$. Positivity means $0<b,c<1$. The three conductances $AB,AC,BC$ are $c,b,1-\max(b,c)$. For $b\ge c$ the areas of $A,B$ are $bc,c(1-b)+(1-b)^2/2$; the third is the remainder. [triangle.py](triangle.py) integrates the densities on both halves and checks the mass Jacobian and all simplex moments through total degree four. The tree centers $A,B,C$ have probabilities $1/2,1/4,1/4$.

Without power cells, deleting $B$ or $C$ leaves $A$ matched to the sample of smaller vertical or horizontal coordinate, respectively. The center is $A$ precisely when those two samples differ, of probability $1/2$ by independent coordinate orders. Symmetry gives the other two probabilities.
