# Spatial lengths versus ordering costs

This note proves the tree estimate used in the [moment argument](moments.md). Tree growth and the hook formula appear in [1–3 in the references](statement.md). Our estimate concerns trees embedded in **one** dimension with a cost for long edges.

Let $T_0=2$, $T_{j+1}=2^{T_j}$ and $L(k)=\min\{j\ge 0:k\le T_j\}$. All logs other than these base-two conventions are natural. For a rooted tree on $k+1$ distinct integer sites let $\ell_v$ be the length of the edge into a nonroot vertex $v$, and $s_v$ the size of its descendant subtree, including $v$. Set
$$
 D=\sum_{v\ne o}\ell_v,\qquad J=\sum_{v\ne o}\log s_v .
$$
The number of orders adding parents before children, root first, is $k!\exp(-J)$. Indeed interleave the orders in the child subtrees by a multinomial coefficient and induct. A nonroot of size one contributes a factor one.

**Claim.** For each fixed $\xi>0$ the minimum of $\xi D+J$ is
$$
 (\xi+o(1))\,k L(k).
$$
The upper bound can use just the interval $0,\ldots,k$ with root 0. The lower bound permits gaps, crossings and arbitrary degrees. This is a statement about the full limit, not only tower sizes.

## Construction

Put $b_0=2^{16}$ and $b_{j+1}=2^{\sqrt{b_j}}$. These are powers of two with even exponents, each dividing its successor. Also $b_j\ge T_{j+2}^4$ by induction: the base is equality and $T_{j+2}^2\ge4T_{j+2}$.

Partition the nonnegative integers into aligned blocks of each length $b_j$. Within a smallest block put a path from its left endpoint, directed to the right. Within each block of length $b_{j+1}$ connect successive left endpoints of the $b_j$ subblocks by directed jumps of length $b_j$. This gives each positive integer just one parent: the initial unit edge if not divisible by $b_0$, and otherwise the jump at the last level of divisibility. Truncation at $k$ gives a tree since parents are smaller.

At level $j$ there are at most $k/b_j$ jumps and the descendant count below each such jump is at most $b_{j+1}$. Indeed the head of the jump is not the left endpoint of its parent block, and only that endpoint can have outgoing edges to other parent blocks. Similarly a unit edge has at most $b_0$ vertices below it. Hence
$$
 \frac Dk\le 1+\#\{j:b_j\le k\}\le 1+L(k),\qquad
 \frac Jk\le\log b_0+\sum_{j\ge0}\frac{\log b_{j+1}}{b_j}=O(1).
$$

## Lower bound at one scale

Write $l=L(k)$. It suffices to treat trees with $D+J\le C k l$, for a sufficiently large fixed $C$ depending on $\xi$, by the construction (or discard higher costs). Fix a real scale $r$ with $l^8\le r$ and $r^{32}\le k$, taking $k$ sufficiently large. Keep all vertices of subtree size at least $r$. They form a connected subtree containing the root; the number of retained edges is at most $J/\log r$.

The sum over all vertices of path lengths to the first retained ancestor is at most $rD$: a discarded edge occurs in fewer than $r$ such paths. Thus intervals of integer radius $R=\lceil r^2\rceil$ around the retained vertices cover at least $k+1-rD/R$ of the distinct sites. On adding intervals in parent-first order, each can add at most $\min(\ell_v,2R+1)$ sites, by comparison just with the parent's interval. Consequently
$$
 k+1-rD/R\le 2R+1+
 \sum_{\text{retained edges}}\min(\ell_v,2R+1).
$$
Retained edges shorter than $\sqrt{\log r}$ account for at most $J/\sqrt{\log r}$. Those longer than $r^4$ account for at most $(2R+1)D/r^4$. In particular, if $r\ge 2^{l^8}$, the edges with
$$
 \sqrt{\log r}\le\ell_v\le r^4
$$
have total length at least $(1-o(1))k$, uniformly in the allowed range. The stronger lower cutoff here ensures $l/\sqrt{\log r}=o(1)$.

## Packing disjoint windows

Start with $r_0=2^{l^8}$ and use $r_{j+1}=2^{r_j^{16}}$. Then $\sqrt{\log r_{j+1}}=\sqrt{\log 2}\, r_j^8>r_j^4$. Take $h=L(r_0^{32})=o(l)$ (for example $L(x)\le 1+\lceil\log_2 x\rceil$ for $x\ge2$, applied after two logarithms). Inductively $r_j^{32}\le T_{h+j}$ since $32 r_j^{16}\le r_j^{32}$. Every $j$ with $0\le j\le l-1-h$ is therefore available, since $T_{l-1}<k$. Summing the uniform lower bound on the $l-h$ disjoint windows yields $D\ge(1-o(1))kl$, as claimed.
