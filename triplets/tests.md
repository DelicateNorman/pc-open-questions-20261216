# Tests for a wrong path count

Use the [binary source model](statement.md) and call the required property robustness. A selection of $m$ sources contains $m$ photons in each group. The total number of empty paths equals the number of excess counts, counting multiplicity. Thus exactly one empty path forces a single double in its group, with both other groups correct. We use only this count criterion.

## Two empty paths is the most one can force

Two different triples cannot share two paths. Otherwise replace the first triple in its prescribed matching by the second one. This changes just one count location; the two triples have different labels because each class is a matching. Thus the hypergraph is linear. Each vertex has $d$ distinct partners in each other part, giving $d\le m$.

For $d\ge2$ in any robust network, take two different sources through a fixed path. Replacing one by the other in the first matching leaves exactly two paths empty by linearity. In particular no larger minimum defect is possible, and testing robustness by changing just one source would test only linearity (any other replacement loses at least two out of three paths).

## A criterion by holes

Take any matching $P$ of $m-1$ edges (no overlaps); write $h$ for the triple of paths left uncovered. The following condition is equivalent to robustness:

* If **any pair** of $h$ occurs together in a source, the entire $h$ must be a source and $P$ must be its own label class with that source removed. In this case no other source may contain two paths from $h$.

Indeed a source containing a pair of holes is not in $P$. Adding it gives at most one empty path and so must give a prescribed selection. Conversely an unwanted perfect selection yields a violation on removing any edge. From a one-defect selection remove a source hitting the doubled path. The remainder is a matching; the removed source covers two of the three holes, violating the condition. Here nonempty parts and positive dimension are understood. See Best et al. [4] for related cover and partial-transversal terminology.

## Two labels at a time

For two labels let a bipartite multigraph have their respective sources as its two sides, with each path an edge joining the two sources that use it. It is cubic. Robustness for this pair alone holds iff the graph stays connected after removing any set of at most two edges.

Starting with the entire first side selected, remove a set $U$ from it and add $V$ from the second side, where $|U|=|V|$. The boundary of $U\cup V$ consists of uncovered paths from $U$ to the complement of $V$, and doubly covered paths from the complement of $U$ to $V$. The two numbers agree by cubicity. Thus a mixed selection with at most one empty path would give a nontrivial cut of size at most two. Conversely, on any such cut the difference between the two crossing counts is $3(|U|-|V|)$, necessarily zero. Therefore that cut supplies precisely a forbidden switch.

Applying this test to every pair is still insufficient: [the order-seven example](graft.md) passes all pair tests and fails with three labels together.

## Charges

If each group is injectively labeled by elements of a common abelian group and the three charges of each source sum to zero, a one-defect selection is impossible. In fact all path charges sum to zero by one prescribed matching. The difference between the doubled and missing charges would have to be zero, contrary to injectivity in their group. This criterion needs a separate test excluding unintended perfect matchings: for example the entire addition table $(a,a+s,-2a-s)$ for $a,s$ modulo 5 has 15 perfect matchings, not just its five prescribed shifts.
