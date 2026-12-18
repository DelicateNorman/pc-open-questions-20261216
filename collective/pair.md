# Charging the two-copy terms

Use [the orbit notation](orbit.md) for an arbitrary state. Let $E$ be the subset of a chosen independent commuting frame consisting of words with support exactly two. The following argument uses only commutations **within this subset**.

Call a local incidence $(i,u)$ central if its label $u$ commutes with the local projections at copy $i$ of every word of $E$. Centrality at one end of a word forces it at the other: each of the two local commutators must agree mod two because their sum vanishes. The central words together score at most $kM$, by assigning one independent label per word as in the orbit note, using centrality and bounding the other factor by one.

For the remaining words the following holds at every incidence $(i,u)$:

1. They all have the same partner copy $j$ at that incidence. Indeed if words involving $(i,u)$ had partners $j$ and $l\ne j$, any edge word at $i$ would meet one of them only at $i$ unless its label was itself $u$ (in which case commutation is automatic). Thus $u$ would be central.
2. The opposite labels in $j$ commute pairwise, since the common labels at $i$ coincide. They are also independent. A dependence of even size would give a zero sum of the corresponding global words. One of odd size would put the singleton $(i,u)$ in the span of $E$, so it commutes with every edge and is central.

It follows that the sum of the opposite biases at any such incidence is at most $M$. Denote the set of **distinct** noncentral incidences by $J$. Summing the charges from the two ends yields
$$
 \text{noncentral pair score}\le \frac{M}{2}\sum_{(i,u)\in J} b(u).
$$
We will also charge only one end when treating a subset of edges touching high-bias labels. The same bound on the sum of opposite biases applies to any subset. This argument would fail without binary independence, even though commutation by itself would still force common partners.
