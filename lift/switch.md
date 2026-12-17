# Random lifts: exchange and deletion

Take a fixed finite undirected loopless graph with labeled edges, permitting parallel edges. At each vertex $v$ take a Hermitian **positive definite** matrix $G_v$ on the tensor product of the incident finite-dimensional complex legs. On edge $e$ of dimension $D_e$ use the unnormalized Bell vector $\Omega_e=\sum_a |a,a\rangle$ in the paired bases and $B_e=|\Omega_e\rangle\langle\Omega_e|$. Write $B=\bigotimes_e B_e$. Then $Z_1=\operatorname{Tr}(B\bigotimes_v G_v)>0$.

Lift to $n$ copies of every vertex; on each edge independently match its two sets of $n$ legs by a uniform permutation. Write $A_n$ for the expectation of the tensor product of all matched Bell operators, ordered on the vertex registers, and
$$
 Z_n=\operatorname{Tr}(A_n G^{[n]}),\qquad
 G^{[n]}=\bigotimes_v G_v^{\otimes n},\qquad Z_0=1.
$$
Thus $Z_n$ is the average partition function before taking the $n$th root. Both $A_n$ and $G^{[n]}$ are invariant under independently permuting the copies of each vertex. Positive definiteness bounds $Z_n$ between two fixed positive exponentials (use $\operatorname{Tr}A_n=\prod_e D_e^n$).

For finite sets of marked vertex copies $S$, define $R_{n,S}$ by contracting all other copies with $G$ and dividing by $Z_n$, so $\operatorname{Tr}R_{n,S}\bigotimes_S G_v=1$. Equivalently, it is the marginal on $S$ of
$$
 \rho_n=(G^{[n]})^{1/2} A_n (G^{[n]})^{1/2}/Z_n
$$
conjugated by the corresponding inverse square roots. This bounds its norm uniformly for fixed $|S|$.

## Switching one edge

Mark one copy $a$ of $v$ and one copy $b$ of $u$ at edge $e=vu$. Label by $A_n^{a:b}$ the average conditional on their two $e$-legs being paired. Then
$$
 B_{e,ab} A_n B_{e,ab}=\left(1+\frac{D_e^2-1}{n}\right) A_n^{a:b}.        \tag{1}
$$
Indeed the Bell operator on the ket reconnects two ends currently paired to different partners and pairs their former partners with coefficient one. On an already matched pair the coefficient is $D_e$. On the bra the factors repeat. Each target permutation with the forced pair has one matched and $n-1$ unmatched preimages. All other matches are unaffected. This argument also proves the same identity for adding a condition on a different base edge.

With $a,b$ and any fixed additional distinct copies marked, (1) holds also for $R_{n,S}$ and the conditioned environment (still normalized by $Z_n$). When contracting the conditioned environment with $G_u$ at $b$, one recovers the unconditioned environment of the remaining marks up to $O(1/n)$. Indeed the unconditioned expression is the average over all choices of the partner of $a$. All choices outside the other marks give the same result by symmetry. The bounded number of exceptional choices are uniformly bounded as well by (1) with both paired copies marked. The argument allows arbitrary observables at the other marks.

## Deleting a layer

Mark one copy of each vertex. Apply (1) for every base edge. All these paired operators act on disjoint legs, and together form the rank-one operator $B$. With the designated pairs forced, the remaining covers are uniform of size $n-1$. Hence
$$
 \operatorname{Tr}(B R_{n,S})=\prod_e (1+(D_e^2-1)/n)\frac{Z_{n-1}}{Z_n}.  \tag{2}
$$
Indeed on the left sandwiching by $B$ gives $\operatorname{Tr}(B R_{n,S})B$, and on the right the conditional environment is $BZ_{n-1}/Z_n$.
