# Energy, independent frames and a general upper bound

Use the Hamiltonian $H_n=-\sum_{i=1}^n Z_i$ and $k$ copies of an arbitrary $n$-qubit density matrix $\rho$. Write $b(v)=|\operatorname{Tr}(\rho P_v)|$ for unsigned Pauli labels $v\in\mathbb F_2^{2n}$, including $b(0)=1$. We use Hermitian Pauli representatives, with commutation given by the binary symplectic form. A word is a tuple $(v_1,\ldots,v_k)$ of labels; its support here is the set of **copies** with nonzero label.

Let $M_k$ be the maximum of minus the energy after a joint Clifford. By the commuting-generator orbit characterization of [Kerzner et al.](https://arxiv.org/abs/2611.35309v1),
$$
 M_k=\max_{\mathcal S}\sum_{v\in\mathcal S}\prod_{i=1}^k b(v_i),
$$
where the words are linearly independent and pairwise commuting. There is no loss allowing fewer than $kn$ words: complete an isotropic independent family to a Lagrangian basis. Such a basis is a Clifford image of the original $Z$ generators and their signs can be set independently, e.g. by Pauli conjugation using a dual basis. Independence is over the binary field even if the density matrix has many dependent labels. The absolute products follow from the tensor power state.

Set $t=\max_{v\ne0} b(v)$ and $M=M_1$. Exclude the maximally mixed state, so $0<t\le M$ and $t\le1$. The ratio in question is $M_k/(kM)$. If a one-copy minimizing Clifford is applied first on every copy, the state becomes Clifford-passive, and the extra work obtainable jointly is exactly $M_k-kM$; the ratio itself uses the polarization relative to the maximally mixed energy zero. Also $M_{k+l}\ge M_k+M_l$ by separate optimization and $M_k\le kn t$, so the supremum over $k$ equals the limit of $M_k/k$ after dividing by $M$.

### Assigning one factor per word

Any independent collection of words can be assigned to copies, one copy per word, so that the labels assigned to each copy are independent there. Take a full-size nonsingular minor of the matrix whose rows are the words. Group its columns by copy and expand the determinant by these column groups. At least one partition of the rows gives a product of nonsingular square minors. In particular every assigned label is nonzero. This assertion alone does **not** say the assigned labels commute.

### Unconditional sublinear growth

Singleton words contribute at most $kM$. Assign the remaining words by the lemma. In one copy sort the assigned magnitudes decreasingly. If the $j$th is $b>0$, then among the first $j$ the largest commuting subset has size at most $u=\lfloor M/b\rfloor$, since it is automatically independent. The largest anticommuting subset has size at most $v=\lfloor b^{-2}\rfloor$: for anticommuting Paulis the squared expectations sum to at most one by squaring their expectation-weighted sum and applying Cauchy–Schwarz.

By the elementary two-color Ramsey recursion $R(c,d)\le R(c-1,d)+R(c,d-1)$ with $R(c,1)=R(1,d)=1$ (partition by edge color from one vertex), we have
$$
 j<\binom{u+v}{u},\qquad \log j\le (M/b)\left(1+\log(1+1/(Mb))\right).
$$
Use $\binom{u+v}{u}\le[e(1+v/u)]^u$ and monotonicity of the log bound in both arguments. A word with at least two factors contributes at most $tb$, hence at most $x=tb/M$ in units of $M$. Substitution yields
$$
 x\log j\le t(1+\log(1+1/(tx)))\le1+\log(1+1/x)
$$
by $M\ge t$ and monotonicity in $t$. For $j>1$, split at $x=1/\log j$ to see
$x\le (1+\log(1+\log j))/\log j$.

There are at most $k\lceil\sqrt n\rceil$ words among the first $\lceil\sqrt n\rceil$ in their copy, each worth at most one in these units. For the rest use $j\le2n$ and $\log j\ge(\log n)/2$. Thus for $n\ge2$,
$$
 \frac{M_k}{kM}\le 1+\lceil\sqrt n\rceil+
 \frac{2n(1+\log(1+\log(2n)))}{\log n}.
$$
This is $o(n)$, not a square-root bound. No inequality identifying the sum of squared biases with the commuting independence number is used.
