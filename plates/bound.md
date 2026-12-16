# A strict upper bound away from perfect registry

Consider the [uniform tiling problem](statement.md) on an even torus of side $L\ge6$. Write $V=L^3$, $N=V/8$, $M=(\ell_1\ell_2\ell_3)^2$. We show that for each $t>0$,

$$
\Pr\left(M^{1/6}\ge\frac{25}{186}+\frac{t}{12}\right)
\le 72\exp\left[-(31/99)^2t^2N\right].
$$

In particular $\limsup\mathbb E M\le(25/186)^6$. This bounds the size of any possible order but does **not** give the requested positive lower bound.

## 1. Alignment and affected cells

Choose one of the eight signs $\sigma\in\{-1,1\}^3$ and partition the sites into cells of size $2^3$ by pairing consecutive coordinates in direction $i$ starting at parity $(-1)^{x_i}=\sigma_i$. Each plate spans two axes. Let $B$ count the pairs (plate, spanned axis) where the plate crosses a cell boundary on that axis. Then

$$
V\sum_i\sigma_i\ell_i=V/2-2B.
$$

Indeed, for each $i$ the sum of $(-1)^{x_i}$ over sites is zero. Plates spanning $i$ cancel in that sum; those normal to $i$ contribute four times the head sign and hence have zero net head sign in that direction. The $V/4$ plates supply two remaining signs each. This proves the identity also on seams. Taking the maximum over the eight choices gives the sum of absolute components. Thus $M^{1/6}\le 1/6$ by AM–GM.

This last deterministic bound is sharp along a subsequence: tile each cell with a pair of parallel plates and use each normal in exactly a third of the cells when $3\mid N$. In contrast, using the same normal in every cell gives product zero.

A cell is affected if any plate enters or leaves it. Write $D$ for their number. The affected sites within each such cell, meaning sites belonging to crossing plates, number at least four: the complement consists of whole plates. Thus $D$ is no bigger than the number of crossing plates, so $D\le B$ even for plates meeting four cells.

On the nearest-neighbor graph of the cells there are $3N$ edges; the side $L/2$ is at least three. Each affected cell has an affected neighbor, since a crossing plate extends to a face neighbor. There are at least $D/2$ edges between affected cells. Counting degrees, the number $G$ of edges between unaffected cells satisfies

$$
G\ge 3N-6D+D/2=3N-11D/2.
$$

## 2. An exactly resamplable pair

Call two adjacent cells sealed as a pair if no plate intersects both their union and its exterior. Their internal geometry is an open $4\times2\times2$ box, including for pairs across a periodic seam. Tiling an open $k\times2\times2$ box gives the recurrence $a_k=a_{k-1}+2a_{k-2}$ for $k\ge2$, with $a_0=a_1=1$: the first slice is one face or the start of two parallel bridging faces (two choices). In the latter case, the two adjacent leftover sites in the slice force the second bridge. Thus $a_4=11$. Nine tilings keep both cells unaffected, since $a_2^2=9$. The other two cross their mutual boundary with two plates. See the separate subset enumeration in [verify.py](verify.py).

Write $J$ for the number of sealed pairs with a crossing. Each uses two affected cells, and such pairs are vertex disjoint, since a crossing to one neighbor precludes a sealed pair with any other neighbor. Thus $2J\le D$. The other sealed pairs are exactly the $G$ clean edges. Set

$$
Y=9J-2G\le \frac{31}{2}D-6N\le \frac{31}{2}B-6N.
$$

For a fixed choice of signs, replacing the interior on any sealed edge and leaving its exterior fixed shows $\mathbb E Y=0$: each fill has equal weight and $2\cdot9-9\cdot2=0$. As a check, the bound on $Y$ then implies $\mathbb E D\ge12N/31$. We need more than an expectation, since signs will be chosen using the sample.

## 3. Simultaneous control of all registries

Partition the edges into at most nine matchings. Use separate colors for each axis; on any cycle along it alternate two colors, giving the last edge a third color if the length is odd.

For each matching, expose all plates not contained in any of its pairs. This determines which pairs are sealed. Conditional on the exposed plates, completions factor over pairs because no additional plate between pairs is allowed. In particular the $m$ sealed pairs have independent uniform fills, regardless of the constrained choices inside the other pairs. The contribution $Y_c$ of this color to $Y$ is a sum of $m\le N/2$ independent centered variables in $[-2,9]$. No independence across colors is asserted. For $u>0$, Hoeffding's inequality conditioned on the exposure gives

$$
\Pr(Y_c\le -u)\le \exp[-4u^2/(121N)]
$$

after averaging (if $m=0$ the event is impossible). Indeed for $m>0$ the conditional exponent is $-2u^2/(121m)$.

If $B\le (12/31-t)N$, then $Y\le-31tN/2$, so some $Y_c\le-31tN/18$. Take the union over nine colors and eight signs. For signs agreeing with the component signs, the identity in §1 gives

$$
M^{1/6}\le \tfrac13\sum_i|\ell_i|
=\tfrac16-B/(12N).
$$

This yields the stated probability bound. The limsup follows using $M\le (1/6)^6$ and then taking $t\downarrow0$. No assertion on convergence, typical phase selection or the approach through finite fugacities is needed.
