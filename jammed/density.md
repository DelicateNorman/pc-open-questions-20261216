# A density result at activity one, submitted for review

Use the [square-lattice specification](statement.md) of Wang, Barg and Kashyap [1, Definition 5.2]. A second question in their §7 concerns the apparent density $1/3$. The finite certificate here gives instead
$$
           0.3179 < \rho < 0.3311 < 1/3
$$
for every translation-invariant Gibbs measure at activity one. We also bound typical square averages [without assuming translation invariance](averages.md). Neither result proves Gibbs uniqueness.

## Finite window identities

A window $B$ has seven rows and seven columns. A state $x$ on it must be independent and must dominate every site off its perimeter: every empty interior site must have at least one occupied nearest neighbor. Write $O(x)$ for the occupied perimeter sites and $R(x)$ for the empty perimeter sites not yet dominated inside the window.

Reject a pattern if two consecutive **noncorner** sites on one side are both in $R$. Their unique outside neighbors would both have to be occupied, violating independence. This test need not recognize every impossible pattern.

Group the surviving patterns by the exact oriented pair $(O,R)$. For a fixed exterior all members of one group are compatible or none are:

* independence across the cut and domination of exterior sites depend on $O$;
* outside domination needed inside depends on $R$.

Thus each nonempty compatible group is sampled uniformly within the group. In particular, an inequality on the **group mean** holds conditionally on the entire exterior if it passes on every enumerated group. It need not hold pointwise. No probabilities of exterior configurations have to be estimated.

## Two integer strip functions

For a rectangular strip of six rows and seven columns compute its own $(O,R)$ **within that strip**. In row-major order, skipping interior sites, take the first perimeter bit to be the least significant. Each set becomes a 22-bit integer. The [table](cuts.txt) has columns $O,R,L,U$.

For a strip $v$ take the lexicographically smaller pair from $v$ and its left-right reflection, and call it $a$. Do the same after top-bottom reflection to obtain $b$. If $a=b$, both scores $h_L,h_U$ are zero. Otherwise look up $\min(a,b)$ and take the last two columns with sign $+1$ when $a<b$, $-1$ otherwise. Omitted entries give zero.

For $r=L,U$ write
$$
 D_r(x)=h_r(x_{\rm top})-h_r(x_{\rm bottom})
       +h_r((x^T)_{\rm top})-h_r((x^T)_{\rm bottom}),
$$
where top and bottom mean the first and last six rows. Define
$$
 F_L(x)=\frac{|x|}{49}+\frac{D_L(x)}{200000},\qquad
 F_U(x)=\frac{|x|}{49}-\frac{D_U(x)}{200000}.
$$
Here $|x|$ counts occupied sites. Each strip difference has mean zero for any translation-invariant law, including ones not invariant under reflection or rotation. In the transposed difference use a horizontal translation. The two corrected scores therefore have the required density as their common expectation.

## Exact checks

For a group $G$ set $N=|G|$, $A=\sum_{x\in G}|x|$ and $B_r=\sum_{x\in G}D_r(x)$. The two integer slacks are
$$
 l=200000A+49B_L-49\cdot63580N,\qquad
 h=49\cdot66220N-200000A+49B_U .
$$
Dividing by $49\cdot200000N$ gives the mean of $F_L$ minus 0.3179, and 0.3311 minus the mean of $F_U$, respectively. [verify.cpp](verify.cpp) enumerates 4,208,078 patterns in 373,204 groups; the minimum slacks are 1,928 and 1,562, and the maximum group size is 144. In particular both slacks exceed the largest group size. Uniformly over the exterior, each desired inequality has margin at least $1/(49\cdot200000)>10^{-7}$.

To see exhaustiveness, choose all occupied sites of odd checkerboard parity. Of the remaining even sites, those adjacent to a chosen site are forbidden, and every available interior even site is forced by domination. Try every subset of the available perimeter even sites. If taking all available even sites would still leave an interior odd site uncovered, the branch can be discarded. Check domination and the noncorner rejection above at the end. This visits every surviving pattern exactly once.

The program uses one spacer bit per row. Temporary neighbor sets are intersected with the window or strip, so there is no horizontal wraparound. The 24 perimeter digits of a group are ternary and fit in 64 bits. The absolute value of any table coefficient is checked to be at most 30,000. A strip difference sum has magnitude at most 120,000 per state. Even assigning all 4,208,078 states to one group, the absolute slack including all three summands is less than $10^{14}$, inside signed 64-bit range. Counts and slacks do not use floating point.

## Independent calculation and discovery

[rows.cpp](rows.cpp) grows the window one independent row at a time, checking disjointness with the previous row and coverage of its interior. Completed square patterns are processed by dihedral orbits, with distinct orbit elements counted once each. It groups the $(O,R)$ pairs up to square symmetry and builds a sparse matrix of the top-minus-bottom differences for every strip key. Unlike the primary program the rows have seven bits without spacers and horizontal shifts are explicitly masked.

The enlarged groups have the same mean corrected scores as each of their oriented groups. Indeed the strip scores are even under left-right reflection and odd under top-bottom reflection. Hence the total $D_r$ is invariant under the two reflections of the square and transpose. Within an enlarged group the horizontal and vertical sums coincide by transposition, so [rows.py](rows.py) checks the vertical term alone with denominator 100,000. Python integer arithmetic on 47,462 enlarged groups gives minimum slacks 3,972 and 888 in this convention.

For discovery only, [search.py](search.py) divides each matrix column by the associated group count and searches for coefficients of the strip differences making every lower or upper inequality true. It minimizes a sum of squared positive violations for targets 0.318 and 0.331, rounds the resulting weights to multiples of $1/100000$ and tests the relaxed targets above. The optimizer's convergence and any assertion about optimality of the bounds are unnecessary.
