# A quadratic comparison without any restrictions on the rates

Use the notation of [the question](statement.md). Call $K\ge1$ a loss for a graph when $E_\sigma\le K E_\tau$ for every dominance pair $\sigma\unrhd\tau$, including trivial shapes. Write $K(G)$ for the infimum over such losses. We prove
$$
 K(G)\le \binom n2\quad(n\ge2).
$$
This improves the $n^3$ loss of Alon [1, Theorem 1.4] but is still size dependent. The proofs also apply when the support is disconnected.

## Disjoint union

Take two nonempty vertex sets $A,B$. On restriction to $S_A\times S_B$, choose a constituent $\alpha\boxtimes\beta$ in $\tau$ (we denote Specht modules by their shapes). There is a constituent $\alpha'\boxtimes\beta'$ in $\sigma$ with $\alpha'\unrhd\alpha,\ \beta'\unrhd\beta$ **simultaneously**. Indeed, consider the Young subgroup permuting entries within blocks of sizes the rows of $\alpha$ on $A$ and of $\beta$ on $B$. It fixes a nonzero vector of $\tau$ by Young's rule in each factor. Thus $\tau$ dominates the sorted union of the block sizes, by the same rule in the full group ([1, proof of Lemma 1.11]). So $\sigma$ does too and has a fixed vector. Project it onto a constituent with nonzero projection; Young's rule on both sides gives the assertion.

For no cross edges, choose a constituent minimizing $E_\alpha(G_A)+E_\beta(G_B)$ in $\tau$. This sum equals $E_\tau$ by the spectrum of a tensor sum. Using the lifted constituent as a trial sector shows
$$
 K(G_A\sqcup G_B)\le \max(K(G_A),K(G_B)).
$$

## Spectral cut

For connected support take a nonconstant first positive eigenfunction $v$ of the ordinary weighted Laplacian, of mean zero, with eigenvalue $\gamma$. Sort the sites so $v_1\le\cdots\le v_n$ and let $d_i=v_{i+1}-v_i$. Some prefix of size $i$ has cut weight $W_i\le \gamma i(n-i)/2$. Indeed
$$
 \gamma\sum_j v_j^2\ge\sum_i W_i d_i^2,\qquad
 \sum_j v_j^2=\frac1n\sum_{p<q}(v_p-v_q)^2
 \le\frac1n\sum_i d_i^2\sum_{p\le i<q}(q-p)
 =\frac12\sum_i i(n-i)d_i^2.
$$
The first inequality drops nonnegative products of gaps along an edge; the second uses Cauchy–Schwarz. Some gap is positive, so the asserted cut exists even allowing ties. The coefficient $1/2$ is attained by the path with edge weights $i(n-i)$: the centered linear function has eigenvalue 2, and applying the bound to the gap forces $\gamma\ge2$.

For the induction take the displayed cut of sizes $a,b$. For disconnected support take any cut with no edges across. Put $G_0=G_A\sqcup G_B$. Since a swap costs at most 2 and all edges are positive semidefinite,
$$
 E_\sigma(G)\le E_\sigma(G_0)+2W
 \le\max(K(G_A),K(G_B))E_\tau(G)+2W.
$$
When $\tau$ is nontrivial and the graph connected, $2W\le ab\gamma\le ab E_\tau(G)$ by the Caputo–Liggett–Richthammer spectral gap theorem (as recalled in [1, (1)]). The same bound is immediate for $W=0$. A trivial $\tau$ forces trivial $\sigma$.

For $n=2$ all comparisons hold with loss one, including zero rates. Put $K=1$ on singleton graphs. For $n>2$ at least one side has size at least two, so by induction the total loss is at most
$$
 \max\left\{\binom a2,\binom b2\right\}+ab\le\binom n2.
$$

In particular a smallest counterexample to the proposed constant must have connected support. In searching for strict violations one can also perturb to rational positive weights and clear denominators by continuity and homogeneity. This does not license restriction to a fixed finite grid.
