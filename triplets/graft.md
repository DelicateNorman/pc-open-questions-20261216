# An exact test for the Li–Liu graft

The grafting operation and its preservation of ideal rigidity are due to Li and Liu [1, Theorem S3.1; see the [sources](statement.md)]. We study what happens to single-report errors in this operation.

Take robust tripartite networks $H,S$ with the same $d$ labels and part sizes $m,q$ respectively, $q\ge2$. Mark one path $v_j$ in each host part $j=1,2,3$ and a path $a_*$ in the first guest part. Write $e_i$ for the guest edge of label $i$ containing $a_*$. Replace $v_j$ with the entire guest part $j$.

* In each host edge of label $i$ replace each occurrence of $v_j$ by the $j$th coordinate of $e_i$. Call these triples inherited.
* Include as internal triples all guest edges except the $e_i$, retaining their labels.

The new part size is $m+q-1$. Each label covers every path once because the inherited edges of label $i$ cover just the guest triple $e_i$ inside the guest. The edges are distinct: inherited ones contract to distinct host triples, and internal ones use a first guest vertex other than $a_*$, never used by inherited edges.

## Obstruction

The number of single-defect selections is **exactly** the number of the following pairs $(Q,P)$:

1. $Q$ consists of $m+1$ distinct host edges covering every path once except for one arbitrary first-part vertex $u$ and $v_2,v_3$, each of which occurs twice. This is the analogue of a quasi-transversal [3, Definition 1] with the repeated indices specified.
2. $P$ consists of $q-2$ internal edges on distinct first coordinates. In parts 2 and 3, $P$ and the inherited images of $Q$ together cover everything exactly once.

These selections miss one nonanchor in the first guest part. They have their double at $a_*$ if $u=v_1$, otherwise at the retained $u$. There are no additional perfect selections.

To prove this, suppose that $m+q-1$ edges miss at most one path. Write $k$ for the number of internal ones. Only these hit the $q-1$ nonanchors of the first guest part, so $k\in\{q-2,q-1,q\}$.

* If $k=q$, one nonanchor is doubled and the missing path is in the first part. Internal edges already cover the other two guest parts exactly, so they give a forbidden guest selection with $a_*$ missing.
* If $k=q-1$, contract the inherited edges back to the host. At $v_j$ the resulting count equals the total occupation of the planted part $j$ minus $q-1$. Its deviation from one is the sum of the planted deviations. Contraction therefore cannot increase the number of missing paths (the sum of the negative deviations in absolute value). Host robustness forces a prescribed matching $i$. On guest paths the inherited hits now agree with $e_i$. Adding $e_i$ to the internal edges gives a guest selection with at most one hole; it must be label $i$ by guest robustness and distinctness. This is precisely a prescribed selection in the graft.
* If $k=q-2$, a nonanchor in the first part is missing, and the internal first coordinates are distinct. The other two groups have no defects, so the inherited edges hit each of their planted parts exactly twice and each retained path once. In the first part there are $m+1$ inherited edges covering the $m-1$ retained vertices and $a_*$. Exactly one of those $m$ positions is repeated. This need **not** be $a_*$. Contracting the inherited edges gives precisely a $Q$ as above, with $P$ the actual internal choices. Conversely every such pair gives a selection with exactly this error, and there is no multiplicity since the two edge types are disjoint and inherited edges contract injectively.

## A safe interface

Suppose the host has injective charge maps $c_1,c_2,c_3$ on its individual parts and all host triples sum to zero. It suffices that
$$
 -c_2(v_2)-c_3(v_3)\ \notin\ c_1(V_1),
$$
where $V_1$ is the first host part. Indeed a surplus $Q$ would require equality for its repeated first coordinate $u$, by summing charges. This condition works for **any** robust guest with the same label count; in particular the guest need not admit charges.

## Four labels at every part size at least 85

Start with the four constant shifts from Li and Liu [1, S1.1] on residues modulo 5: for each $s=0,1,2,3$ take the five triples $(a,a+s,-2a-s)$. Use fresh hosts for subsequent steps. For a prime $p$ from the following table take the three parts each equal to the **nonzero** residues modulo $p$. For each listed slope $l$ use
$$
 \{(a,la,-(l+1)a):a\ne0\}.
$$

| $p$ | slopes | part size | increment |
| --- | --- | --- | --- |
| 11 | 1, 2, 3, 7 | 10 | 9 |
| 13 | 1, 2, 3, 5 | 12 | 11 |

These are edge-disjoint matchings by the slope and unit conditions. All three networks have zero charge sum on each edge; this rules out a single defect by [the charge test](tests.md). Here is a reproducible finite proof that each has exactly four perfect matchings. For each row $a$ in increasing order maintain the counts indexed by the sets $B,C$ of used coordinates in the other two parts. Start at one for the empty pair. For every allowed $(a,b,c)$ with $b\notin B,c\notin C$, add the old count to $(B\cup\{b\},C\cup\{c\})$ in the next row. The final full-pair entries for sizes 5, 10, 12 are respectively 4, 4, 4. The recurrence partitions the selections by their last row; [family.py](family.py) runs the equivalent bit-set check and independently checks the holes criterion with 30, 60, 120 partial matchings respectively. See [checks](checks.md).

Choose $v_1=v_2=1,\ v_3=-1$ as host charges. The negative sum of the last two is zero, absent in the first part. Thus starting with the size-5 guest and repeatedly placing the current guest in a fresh host gives all sizes $5+9x+11y$ for nonnegative integers $x,y$. For $m\ge85$ take $0\le y\le8$ with $y\equiv 5(m-5)\pmod 9$. Then $m-5-11y$ is a multiple of 9 and at least $80-88=-8$, hence nonnegative. This gives $x$. In [graft.py](graft.py) the nonzero residues are stored with indices one less than their charge; the interface is $(0,0,p-2)$.

## Failure at size seven

Use shifts $0,1,2$ in the same additive formula $(a,a+s,-2a-s)$ on the host modulo 5 and guest modulo 3. Both are robust by direct counting. Take $a_*=0$ and $v=(0,3,2)$ in ordinary residue notation. Index guest paths first in each part, followed by retained host paths in increasing order. There is exactly one single-defect selection, namely
$$
 (6,6,0),\ (0,4,6),\ (4,1,3),\ (0,5,5),\ (3,2,4),\ (5,3,1),\ (1,0,2).
$$
The first part has a repeated 0 and missing 2. All three two-label subfamilies pass the test, but this selection uses all three labels. There are still only three perfect matchings.

For $v=(0,0,3)$ the sum of the selected host charges is nonzero. Yet the following seven triples give a defect:
$$
 (3,3,0),\ (4,5,3),\ (6,1,4),\ (0,4,1),\ (4,6,6),\ (5,2,5),\ (1,0,2).
$$
Here the double is at the retained first coordinate 4, not at $a_*$. This is why the safe interface has to check against the full first charge set. The condition is sufficient, not necessary; the example with interface $(0,0,0)$ passes. The counts can be checked by enumerating all $\binom{21}{7}$ subsets for each graft.
