# A four-variable covariance inequality

Let a law on a product of $d\le4$ finite alphabets be obtained from a product measure by multiplying by a weight $1\le w\le5$ and normalizing. For real functions $f_i$ of the separate variables,
$$
 \operatorname{Var}\big(\sum_i f_i\big)\le 2\sum_i\operatorname{Var}(f_i).       \tag{1}
$$
This is strict for a nonconstant collection on the product support if $1<w<5$ everywhere. Thus strictness holds whenever the ratio of extreme weights is less than five, by an overall rescaling. The proof uses a finite [integer certificate](verify.py).

## Two reductions

Write $Q=2\sum_i\operatorname{Var}(f_i)-\operatorname{Var}(\sum_i f_i)$. If $Q<0$, fix all but one of the underlying product marginals, keeping the table and functions fixed. The **tilted** mixture weights of the slices indexed by this coordinate can be varied freely: divide by their positive slice partition functions and renormalize to get the required product marginal. Hold the tilted mean of $\sum_i f_i$ fixed, a linear constraint on that mixture. On the resulting polytope $Q$ is concave: the only nonlinear contributions are minus twice the squares of the individual means. A minimum occurs at an extreme point, which has at most two positive entries by normalization and the one linear constraint. Repeat for each coordinate. Thus a violation persists on binary alphabets (constant coordinates can be omitted). The actual values of $f_i$ need not be binary digits, since on two points they are affine functions of those digits.

Now fix the product law. Vary the weight of just one cell. For the tilted law this amounts to changing the mass $t$ of that cell, with the conditional distribution on the other cells fixed. Each variance equals $(1-t)$ times the conditional variance plus $t(1-t)$ times the squared difference between the selected value and the conditional mean. Hence $Q/(1-t)$ is affine in $t$. A violation can be moved to one endpoint, successively in every cell. It is therefore enough to check tables with entries one or five. This argument ignores cells outside the support and is unnecessary on a singleton. Conversely, once nonnegativity has been proved for all tables, equality at a strictly interior table would propagate to each endpoint in each cell. At the all-one table $Q=\sum\operatorname{Var}(f_i)$, proving strictness.

## Determinant polynomial

For a binary table use odds $t_i>0$ in the product measure and
$$
 Z=\sum_{x\in\{0,1\}^d} w(x)\prod_i t_i^{x_i},\qquad Z_i=\partial_i Z .
$$
Let $C$ be the covariance of the binary digits under the normalized tilted law. We require $H=2\operatorname{diag}(C)-C$ positive semidefinite. Multiplying by $Z^2$ and dividing row $i$ by $t_i$ gives
$$
 A_{ii}=Z_i(Z-t_i Z_i),\qquad A_{ij}=t_j(Z_i Z_j-Z Z_{ij})\quad(i\ne j).
$$
The sign of the determinant is unchanged. Only that sign is required at each stage: induct on $d$ (one variable is immediate). Every proper principal minor already comes from a lower-dimensional law obtained by integrating out other coordinates, with weights still in $[1,5]$. The lower-dimensional induction includes non-endpoint weights. Thus a nonnegative full determinant on endpoint tables proves the binary result by the principal-minor criterion, and the reductions then apply.

Write $D=\det A$. Its degree in each variable is at most $r=2d-2$: in its own row a variable is absent by multiaffinity and cancellation, in its column it has degree at most one, and elsewhere at most two. The degree bound also covers a permutation term selecting the diagonal of that variable.

## Checking nonnegativity

The mask encoding uses bit $i$ of a cell index for coordinate $i$ (starting at zero), and bit $x$ of the mask indicates weight five in cell $x$. Independent bit flips and permutations suffice as symmetries: flips invert the corresponding odds and change only signs of the associated centered variables. The checker generates every orbit, and computes integer polynomial coefficients directly. A [second calculation](replay.py) uses generators of the symmetry group and computes the covariance numerators from raw weighted sums on the whole grid $\{1,\ldots,r+1\}^d$. It checks $\det(Z^2H)=(\prod_i t_i)D$ there, enough by interpolation after dividing by $\prod_i t_i$.

For each variable split the odds into $[0,1]$ and $[1,\infty)$. Substitute $t=x/(1+x)$ or $t=(1+x)/x$ for $x>0$ and clear the positive denominator to degree $r$. The two maps on coefficients are the matrix $M_{ij}=\binom{r-i}{j-i}$ (zero for $j<i$) and the same matrix with reversed rows, using indices 0 through $r$. Endpoints follow by continuity. A nonnegative coefficient list is a certificate. Otherwise for a negative coefficient at index $I$, look for positive coefficients at $I\pm v$. Spending $c$ units from each and adding $2c$ to the central coefficient subtracts
$$
 c\big(x^{(I+v)/2}-x^{(I-v)/2}\big)^2\ge0 .
$$
Here vector exponents denote products. The greedy choices have no role beyond finding certificates. The checker requires the resulting coefficients all to be nonnegative.

For unresolved charts, set $u=x/(1+x)$. The coefficient list of a univariate slice now represents $\sum_i a_i u^i(1-u)^{r-i}$ after multiplication by $(1-u)^r$. Substitution $u=v/2$ and multiplication by $2^r$ gives the coefficient transform $\binom{r-i}{j-i}2^{r-j}$ by expanding $(2-v)^{r-i}=((1-v)2+v)^{r-i}$. Reversing both indices covers the upper half. The program repeats the direct and square tests, bisecting cyclically when needed.

For mask 385 the last subdivision stage first inverts the first three $x$ coordinates (reversing polynomial coefficients after clearing denominators). The remaining corner after 32 consecutive lower choices has $0\le u_i\le1/256$, i.e. $0\le x_i\le1/255$ in these inverted charts. The checker uses the **pre-subdivision** polynomial in $x$, requires nonnegative constant and linear coefficients, and proves its quadratic part strictly exceeds $2{,}000{,}000\sum x_i^2$ away from zero by Sylvester's criterion. Each monomial of degree $h>2$ is bounded by $255^{2-h}\sum x_i^2$ there. The sum of the resulting bounds on all negative higher terms is smaller than the quadratic lower bound. No other box is left unverified.

| Degree | Endpoint tables | Orbits | Coefficient test | Squares | Charts subdivided |
|---|---:|---:|---:|---:|---:|
| 2 | 16 | 6 | 24 | 0 | 0 |
| 3 | 256 | 22 | 170 | 6 | 0 |
| 4 | 65,536 | 402 | 6,089 | 334 | 9 |

The nine charts finish in 236 children certified by coefficients or squares and seven corners. Polynomial transforms use Python integers (object arrays), determinants use integer arithmetic and the tail bound uses fractions.
