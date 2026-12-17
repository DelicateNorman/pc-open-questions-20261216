# Four qubits: an exact interval

This is a partial result for the [general conjecture](statement.md). We submit for review the full four-qubit comparison for
$$
 14/41\le p\le 4/3.
$$
For the sum of the top **two** eigenvalues we get $2/11\le p\le4/3$. The top eigenvalue and ranks 5–16 obey the comparison on the whole interval $0\le p\le4/3$. No optimality of the new cutoffs is claimed.

We use the marginal expansion and reflection in [2–4], the deficit approach of Yu [3], and the pair and spin-flip estimates in [4, 5]. See also the clipped sum argument in [6]. We include proofs here. Our main addition is the [three-copy certificate](certificate.md) comparing deficits at the missing ranks. It is independent of the numerical evidence in those works.

## Expansion

By convexity of the largest-$k$ eigenvalue sum $K_k$, it suffices to take a pure input $P$. Write $P_0=|0000\rangle\langle0000|$. For $0<p<1$, let $x=2(1-p)/p$. With identities on the omitted sites, define
$$
 R_j(P)=\sum_{|S|=j}P_S\otimes I_{S^c},\qquad P_S=\operatorname{Tr}_{S^c} P .
$$
Thus $R_0=I,\ R_4=P$ and the output scaled by $(2/p)^4$ is $\sum_{j=0}^4 x^jR_j(P)$. For $P_0$, the entries of $R_j$ on weight-$w$ words are $\binom{4-w}{j}$ (zero if $4-w<j$). Hence **all reference sums use the same ordering**. For any rank-$k$ orthogonal projection $E$ write
$$
 d_j=K_k(R_j(P_0))-\operatorname{Tr}(E R_j(P)).
$$
We must show $\sum x^j d_j\ge0$ for every such $E$, by the variational principle.

At $p=0,1$ the claim is immediate. For $p>1$ apply the qubit spin flip $L(A)=(\operatorname{Tr} A)I-A=J A^{\mathsf T} J^\dagger$ with $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Then $D_{p,2}=D_{2-p,2}L$. The fourfold flip $\widetilde P=L^{\otimes4}(P)$ is a state, by full transpose and unitary conjugation, and the reference flips to a pure product. Thus the range already covered at $2-p\in[2/3,1)$ suffices. The same flip gives
$$
 \widetilde P=I-R_1+R_2-R_3+P. \tag{1}
$$

## The three critical ranks

For $k=2,3,4$ the four nonconstant reference prefixes in increasing $j$ are $3k+1,3k+3,k+3,1$. As $E$ varies we have
$$
 d_1,d_2,d_4\ge0,\qquad
 d_1=d_2-d_3+d_4+\operatorname{Tr}(E\widetilde P).
$$
The identity follows from (1); positivity of the three individual deficits is proved below. The [certificate](certificate.md) gives
$$
 d_3\ge-r_kd_2,\qquad r_2=1/8,\quad r_3=r_4=7/20 .
$$
For $0\le x\le1$ group $x^2 d_2+x^3d_3\ge0$. For $x\ge1$ substitute the identity:
$$
 \sum_j x^j d_j=
 x(1+x)[d_2+(x-1)d_3]+(x+x^4)d_4+x\operatorname{Tr}(E\widetilde P).
$$
Thus $x\le 1+1/r_k$ suffices, or $p\ge 2r_k/(1+3r_k)$, giving the stated fractions.

## Remaining ranks and layers

At rank one use $\|P_S\|\le1$ for each term. At all ranks $d_4\ge0$, and $d_1\ge0$ by independently decomposing each one-site marginal into pure states. Every resulting tuple is carried to the reference tuple by local unitaries. For $k\ge5$, the reference $R_3$ already attains its full trace 8, so $d_3\ge0$ as well.

Here is a short way to finish $d_2\ge0$ using the estimates in [4]. For $k\le5$ group the six pairs into three complementary pairs of pairs. In one grouping the operator is $P_{ab}\otimes I+I\otimes P_{cd}$. Its spectrum is the list of pairwise sums of two identical probability vectors by the Schmidt decomposition. The largest entry is at most 2 and all others at most 1. Thus $K_k(R_2)\le3(k+1)$, the reference value for these ranks.

For $k\ge5$ put $m=16-k\le11$. The target bottom-$m$ sum is $\max(0,m-5)$, since the product eigenvalues are $6,3^{[4]},1^{[6]},0^{[5]}$ (multiplicities in brackets). By (1),
$$
 R_2\succeq R_1-I
$$
because $R_3\succeq2P$: each embedded triple marginal dominates $P/2$ by splitting the input vector at the omitted qubit into two terms and applying Cauchy–Schwarz. Also $R_2\succeq0$. Thus each ordered eigenvalue of $R_2$ is at least the positive part of the corresponding eigenvalue of $R_1-I$; this is eigenvalue monotonicity, not an operator monotonicity assertion about positive parts.

Let $q_i\le1/2$ denote the smaller marginal eigenvalues, $r_i=1-2q_i$, and $a=\sum_i q_i$. For eigenvalues $z$ of $R_1$, counted with multiplicity,
$$
 \sum_z (2-z)_+=4\mathbb E\left|\sum_i r_i\epsilon_i\right|
$$
for independent uniform signs, by the spectrum $2+\frac12\sum r_i\epsilon_i$. If $a\ge1$, then $\sum r_i\le2$. The expectation is at most 1 by convexity on the cube cut by that inequality: the vertices have at most two unit entries and the rest zero (a fractional entry could be varied, or two varied oppositely). If $a<1$, then $q_i\le a/2$. Indeed on the complementary three sites the product of the leading eigenvectors has probability at least $1-\sum_{j\ne i}q_j$ by a union bound, and at most $1-q_i$ by Schmidt. Thus $q$ is a mixture of permutations of $(a/2,a/2,0,0)$ by the same vertex argument. At the corresponding $r=(1,1,1-a,1-a)$ the expectation is $1+(1-a)/2$ by conditioning on the first two signs. By convexity this bounds the expectation for the mixture.

The total shortfall below 1 of the eigenvalues of $R_2$ is therefore at most $\sum_z(2-z)_+$, with at least $(1-a)_+$ subtracted because the minimum $z=a$ gives the lower bound $\max(0,a-1)$ instead of $a-1$. The result is at most 4 for $a\ge1$, and at most $6-2a-(1-a)=5-a$ otherwise. This gives the required bottom sum.
