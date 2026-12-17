# A degree-dependent lower correction

The discussion in §7 of [1] asks also about nonregular networks. Here is an extension of the elimination proof in [1, §2.2]. We make no upper claim for irregular graphs. See [the problem](statement.md) for edge conventions and references.

Let the positive degrees $d_v$ be even but not necessarily equal. Write
$$
 s(d)=2^{-d/2}\binom{d}{d/2},\qquad
 \lambda(d)=(d-1)\log\frac{d}{d-1}.
$$
For a simple cycle $C$, counting loops and parallel pairs as in the proposal, let $D_C=\max_{v\in C}d_v$. Then
$$
 \log\frac{\varepsilon(G)}{\prod_v s(d_v)}
 \ \ge\ \sum_C\lambda(D_C)\prod_{v\in C}\frac1{d_v-1}.
$$
The maximum enters by eliminating vertices in nondecreasing degree order. The function $\lambda$ increases since $\log(1+x)>x/(1+x)$ for $x>0$.

Write $R(G)$ for the orientation ratio and $W(G)$ for the right hand side. Remove a vertex $v$ of smallest degree $d$ with $k$ loops. Match its remaining $2a=d-2k$ incidences uniformly in pairs and splice each pair of incident edges into one labeled edge on the remaining vertices. This gives a random graph $G'$ with the original remaining degrees. If $a=0$ the matching is empty. Counting an orientation together with a compatible matching gives
$$
 R(G)=\left(\prod_{j=0}^{k-1}\frac{d-2j}{d-2j-1}\right)\mathbb E R(G').
$$
Indeed each old orientation allows $a!$ matchings pairing opposite directions. For each of the $(2a-1)!!$ matchings, each orientation of the spliced graph extends in $2^k$ ways. Divide by $s(d)$ at the removed vertex, using $s(0)=1$ and $s(d)/s(d-2)=2(d-1)/d$.

A cycle avoiding $v$ persists. A nonloop cycle through it shortens if its two incidences are paired, an event of probability $1/(d-2k-1)$ when such cycles exist. The weight then acquires a factor $d-1$, because the maximum degree on the surviving cycle is unchanged. This includes shortening a two-edge cycle into a loop. These images are distinct for a fixed matching by the labels on the spliced edges. Even if new cycles also arise, we conclude
$$
 \mathbb E W(G')\ge W(G)-k\log\frac{d}{d-1}.
$$
The subtracted term is the weight of the lost loops. Each factor in the orientation recursion is at least $d/(d-1)$. Induction from the empty graph and $\log\mathbb E R(G')\ge\mathbb E\log R(G')$ finish the proof.

For degree two every component is a cycle, the corrections are exact and the log ratio is the number of components times $\log2$. For constant degree the formula gives [1, Theorem 1.1].
