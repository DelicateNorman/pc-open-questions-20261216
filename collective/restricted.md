# Sharp leading constant under a top-weight condition

Sort the nonidentity magnitudes $b_1=t\ge b_2\ge\cdots$ of a single $n$-qubit state. Assume just
$$
 \sum_{j=1}^{2n}b_j^2\le 1. \tag{1}
$$
In particular this holds if $2^n\operatorname{Tr}\rho^2\le2$ by Pauli orthogonality. It also holds when the nonzero nonidentity labels are independent: conjugation by a single Pauli flips all their signs by nondegeneracy of the binary symplectic form. Thus $I\pm(2^n\rho-I)$ are both positive, giving $2^n\operatorname{Tr}\rho^2\le 2$.

We claim uniformly in the number $k$ of copies
$$
 \frac{M_k}{kM}\le\sqrt{n/2}+8 n^{1/4}+3 .
$$
Hence under (1) the supremum has leading coefficient $1/\sqrt2$ in units of $\sqrt n$, by the [flat family](family.md).

In a list of at most $2nk$ distinct incidences $(i,u)$ the sum of squared biases is at most $k$ even if some copies have more than $2n$ incidences. Indeed no label can occur more than $k$ times, so fill $k$ repetitions of each of the top $2n$ to bound this sum. This applies to any single-factor assignment of independent words as well. We measure scores below in units of $kM$.

Singletons cost at most one. By [the pair lemma](pair.md) central pairs cost at most one and noncentral pairs at most $\sqrt{n/2}$ by Cauchy–Schwarz on their at most $2nk$ distinct incidences.

If $t\le n^{-1/4}$, assign one independent label to each word of support at least three. The two other factors cost at most $t^2$. The assigned magnitudes sum to at most $k\sqrt n$ by Cauchy–Schwarz, so these words add at most $t^2\sqrt n/M\le n^{1/4}$. This proves the bound in this regime.

If $t>n^{-1/4}$, sharpen the pair estimate. For pairs having both factors below $\eta=t/8$, assign one independent label each. Their normalized contribution is at most $\eta\sqrt n/M\le\sqrt n/8$. For the other noncentral pairs charge just a high end. Summing $M b(u)$ at each high incidence, their normalized contribution is at most $1/\eta<8 n^{1/4}$ since $b\le b^2/\eta$ there. We count central pairs separately as before.

Finally for support at least three, in the assignment set aside every incidence of one particular maximizing label. There are at most $k$ such occurrences. On the remaining assigned incidences, the sum of squared biases is at most $k(1-t^2)$: the **total** number assigned is at most $kn\le k(2n-1)$ and no label occurs more than $k$ times. Sort and majorize the sum of squares by $k$ repetitions of each of $b_2^2,\ldots,b_{2n}^2$ regardless of the distribution across copies. Hence the normalized score from these words, including those set aside, is at most
$$
 \frac{t^2}{M}\left(t+\sqrt{n(1-t^2)}\right)
 \le 1+\sqrt n/2.
$$
Here $t\sqrt{1-t^2}\le1/2$. Combining gives $3+8 n^{1/4}+(5/8)\sqrt n$, sufficient since $5/8<1/\sqrt2$. Condition (1) is not assumed for the main open question.
