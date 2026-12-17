# Negative association at fixed internal partitions

Here is a conditional version of [Wei's inequality](statement.md). Forget boundary contacts and retain the two green noncrossing partitions separately, denoting the pair by $\Pi$. Then
$$
 \Pr(A\cap B\mid\Pi)\le \Pr(A\mid\Pi)\Pr(B\mid\Pi).
$$
We give a proof and a small example showing why averaging alone falls short.

## One walk

Call a block outer if its span is not contained in the span of a different block. Its span joins its first and last vertex, with a singleton allowed. The steps inside every outer span are forced. Indeed between two successive vertices of a block, the first step goes up and the last goes down. Between them is a nonnegative bridge at the next, odd, level. Each primitive excursion of that bridge wraps one outermost green block of the intervening subpartition: its first and last steps surround a nonnegative bridge at the next even level. The visits to that even base form that block, and one repeats inside its consecutive intervals. This recursively determines all steps, with the empty interior and singleton as base cases. Conversely this construction realizes the specified internal blocks.

Between consecutive outer spans there are two steps. The choice $+-$ would join the blocks. Name the remaining choices $D=--$, $N=-+$ and $U=++$. Ignoring $N$'s, all $D$'s must precede all $U$'s. Otherwise a $U$ followed by a $D$ in the reduced sequence would give a new edge: from the gap just before the rise to the gap just after the fall, the interior is strictly higher even with intervening $N$'s. Conversely this order creates no new edge. An edge leaving a span to the right would have to start at its last vertex (any earlier vertex already has a first return, or is nested). It would require a $U$ with a later $D$. Finally the last single step is free.

The left contacts are on the first block and the blocks following $D$. The right contacts are on blocks preceding $U$, plus the last block if the last step is positive. This follows by inspecting strict records: each $D$ takes the level down two before any $U$, while $N$ dips only one and returns. The analogous suffix inspection gives the right contacts.

For $b$ outer blocks there are exactly $(b+1)2^{b-1}$ words. Choose any subset of the $b-1$ gaps, a cut in that subset to separate $D$ from $U$, and either final sign. This gives $2\sum_{i=0}^{b-1}\binom{b-1}i(i+1)$ possibilities.

## Applying positive association

Let $d_i$ indicate $D$ at gap $i$ and $z_i$ indicate that the gap is **not** $U$. Take the last bit to be 1 for a negative final step. Exactly the assignments with $d_i\le z_j$ for every $j\le i$ are allowed. In particular $j=i$ excludes conflicting labels. These constraints are closed under coordinatewise minimum and maximum. Given the partition, our measure is uniform on this finite distributive lattice. Left contacts increase and right contacts decrease.

Use the product of this lattice for the top with the order-reversed lattice for the bottom. The conditional distribution is uniform by independence. Connectivity is now fixed, so $A$ is increasing and $B$ is decreasing. The FKG inequality [4] applies because the uniform weights satisfy the lattice condition with equality. Apply it to $A$ and the complement of $B$ to obtain the conditional inequality.

## Mixing does matter

At $n=2$ one side has either one connected block $C$ (two words) or two singletons $S$ (six words). The conditional probabilities obtained from the gap choices are

| Top, bottom | $A$ | $B$ | Both |
|---|---:|---:|---:|
| $C,C$ | $1/2$ | $1/2$ | $1/4$ |
| $C,S$ | $2/3$ | $1/2$ | $1/3$ |
| $S,C$ | $1/2$ | $2/3$ | $1/3$ |
| $S,S$ | $4/9$ | $4/9$ | $5/36$ |

For instance in $S,S$ either both have a $U$, or both have a $D$ and both final signs are positive, for simultaneous crossings. Weighting by $1,3,3,9$ out of 16 gives
$$
 \mathbb E[\Pr(A\mid\Pi)\Pr(B\mid\Pi)]=145/576>1/4,\qquad
 \Pr(A\cap B)=14/64 .
$$
Controlling the sign of the within-group covariance alone is insufficient.
