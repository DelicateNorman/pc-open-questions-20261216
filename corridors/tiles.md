# A local random square partition

This note supplies the geometry for [one forcing stage](stages.md).
All distances in the construction are in the maximum norm.
Let $L=2^k$ for a sufficiently large integer $k$. At every lattice site
take independent continuous priorities and independent uniform offsets
in $\{0,\ldots,L-1\}^2$. Use independent copies for different partitions.
These data can be taken from a single independent uniform label per site
by disjoint infinite sets of binary digits, ignoring a null set.

## Selection

Let $a(x)$ be the site of largest priority within distance $4L$ of $x$.
Break any ties lexicographically; comparisons commute with translations.
Each possible winner $a$ has its own nested dyadic grids: at side
$n\in\{1,2,4,\ldots,L\}$ the squares have lower corners
$a+\mathrm{offset}(a)+n\mathbb Z^2$ and contain $n$ sites per side.
A square of this grid is eligible if every site of it has winner $a$.
At $x$ use the largest eligible square containing $x$ in the grid of
$a(x)$. There is always a singleton. This is a partition: overlapping
eligible squares have the same winner and are nested. Determining the
square of $x$ needs labels only within distance $5L$ of $x$.

Write $D$ for the side selected at zero. At any grid side $n\le L$,
if the largest priority in $B_{4L+n}$ lies in $B_{4L-n}$, every
point of $B_n$ has that same winner. Here $B_r=[-r,r]^2\cap\mathbb Z^2$.
Therefore
$$
 \Pr(D<n)\le1-\frac{(8L-2n+1)^2}{(8L+2n+1)^2}\le n/L.
$$
In particular $\Pr(D=n)\le2n/L$ by using the next side (trivial at
$L$). Given $D=n$, the relative position of zero is uniform on
$\{0,\ldots,n-1\}^2$, since the possible lower corners have equal
probabilities by stationarity and define disjoint events. This reasoning
does not assume independence of the winner geometry and the chosen side.

## Interiors and collars

On sides $n\ge\sqrt L$ put $w_n=k\lceil\sqrt n\rceil$.
In local coordinates retain as the interior the square
$$
 [4w_n,n-4w_n-2]^2\cap\mathbb Z^2
$$
of odd side $n-8w_n-1$. Take $L$ large enough that these sides are
positive and comparable to $n$. Smaller tiles retain nothing.
Let $G_L$ be the complement of the union of retained squares and
$G_L^{+b}$ its closed $b$-neighborhood. The retained squares enlarged
by their own $w_n$ are pairwise at distance greater than two: the
enlargements stay well inside their disjoint tiles. Overlap of the
larger test regions used in single-square estimates would be harmless.

For integer $0\le b\le\sqrt L$,
$$
 \Pr(0\in G_L^{+b})\le C k/\sqrt L .
$$
Indeed the small tiles contribute at most $2/\sqrt L$. On a tile of
side $n\ge\sqrt L$ the conditional fraction within the enlarged collar
is at most $4(4w_n+1+b)/n$ by counting strips (an upper bound even if
the strips overlap). Multiply by $2n/L$ and sum over dyadic $n$.
Use $\sum_{n\le L}\sqrt n\le4\sqrt L$ on these sides and at most
$k+1$ summands. The same local test has radius at most $5L+b$.

## A shared row event

With probability at least $k/(9\sqrt L)$ the entire segment
$[-L,L]\times\{0\}$ lies in $G_L$. To see this, require the largest
priority in $B_{6L}$ to lie in $B_{2L}$, an event of probability at
least $1/9$. All sites in $B_{2L}$ then have the same winner. Each
grid square of side $L$ meeting the segment is contained in $B_{2L}$,
so it is selected. Independently of this priority event, the vertical
offset of that winner places row zero among the first $w_L$ rows of
these squares with probability $w_L/L\ge k/\sqrt L$. This is the
shared event used in [the lower bound](obstruction.md).
