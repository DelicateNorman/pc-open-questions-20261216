# Three copies and two complementary tests

We prove the estimate used in [the four-qubit argument](layers.md). For any pure four-qubit state $P$ and any rank-$k$ orthogonal projector $E$, use
$$
 d_2=3k+3-\operatorname{Tr}(E R_2(P)),\qquad
 d_3=k+3-\operatorname{Tr}(E R_3(P)),\qquad
 d_4=1-\operatorname{Tr}(EP).
$$
Then
$$
 d_3+r_k d_2\ge0,\qquad r_2=1/8,\quad r_3=r_4=7/20.
$$

This proof uses a finite exact calculation. The [certificate](rays.json) gives 15 integer vectors for each rank. The [checker](verify.py) recovers their nonnegative rational weights by linear algebra. Each vector evaluates a quadratic form of a positive matrix, as shown below. A [second checker](direct.py) reconstructs the weighted identities directly from the eight-dimensional local matrices.

## Tests on three copies

Label the four-qubit registers 1, 2, 3. Start with $P\otimes P\otimes E$ and $P\otimes P\otimes(I-E)$. Average over simultaneous permutations of the four sites and over the identity and entrywise complex conjugation. Call the results $X,Y$. Both are positive before and after transposing any one **whole register** and then conjugating that register by $J^{\otimes4}$ with $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. This follows term by term by positivity of a full transpose on each tensor factor. We never transpose an individual qubit of an entangled input to infer positivity.

Group the three qubits at each site. Denote local swaps by $F_{12},F_{13}$ and let $Q$ project onto the totally symmetric part of these three qubits (average of all six permutations).
 Define
$$
 S=(I+F_{12})/2-Q,\quad T=(I-F_{12})/2,\quad U=2S F_{13}T,\qquad
 G=(Q,S,U,U^\mathsf{T},3T).
$$
The last four entries in row-major order are indexed by pairs $(0,0),(0,1),(1,0),(1,1)$. The identities $UU^\mathsf{T}=3S,\ U^\mathsf{T}U=3T$ follow by multiplication (also checked in direct.py). Thus those four matrices are $V_i V_j^\mathsf{T}$ with $V_0=S,V_1=U^\mathsf{T}$.

For a real symmetric operator $Z$ on the registers define coordinates on words $w\in\{0,1,2,3,4\}^4$:
$$
 z_w=\operatorname{Tr}\left[Z\bigotimes_{i=1}^4 G_{w_i}\right].
$$
For $0\le m\le4$, form a $2^m$ square matrix $B_m(z)$ indexed by $m$-bit strings in lexicographic order. The entry at $(u,v)$ uses $4-m$ initial zero symbols, followed by the symbols $1+2u_i+v_i$. For positive $Z$ this matrix is positive: the operator for each entry is $W_u W_v^\mathsf{T}$ with $W_u=Q^{\otimes(4-m)}\otimes\bigotimes_i V_{u_i}$. Test any real linear combination of the $W_u$ against $Z$.

Write $x,y$ for the two coordinate arrays. They are invariant under site permutations and simultaneous swaps of symbols 2 and 3 (transpose). Both counts of symbols in $\{3,4\}$ and in $\{2,4\}$ must be even for a coordinate to be nonzero.
 Indeed global swap of registers 1 and 2 acts as identity separately on either side of the input, since $P$ is pure. Multiplying the local matrices by $F_{12}$ on the left or right gives exactly the corresponding signs. This leaves 17 coordinates of $x$.

## Local substitutions

Spin-flipped transpose on local factor $a$ replaces a local test $G_i$ by $I_a\otimes\operatorname{Tr}_a G_i-G_i$ with factors restored to their sites. This map is self-adjoint for the trace pairing. In the list $G$, the rows of coefficients for $a=1,3$ are respectively
$$
 A_1=\frac16\begin{pmatrix}
 2&2&-2&-2&2\\
 1&1&2&2&1\\
 -3&6&-3&3&0\\
 -3&6&3&-3&0\\
 9&9&0&0&-3
 \end{pmatrix},\qquad
 A_3=\frac13\begin{pmatrix}
 1&4&0&0&0\\
 2&-1&0&0&0\\
 0&0&-3&0&0\\
 0&0&0&-3&0\\
 0&0&0&0&3
 \end{pmatrix}.
$$
These identities can be checked on the eight basis vectors. In particular all blocks $B_m(A^{\otimes4}z)$ are positive for $A=I,A_1,A_3$ and $z=x,y$. The certificate numbers them $15s+5a+m$ using the zero-based side $s$ and map index $a$ in the indicated orders.

Let $\mu_h$ be the probability of exactly $h$ minus signs in the four local swap measurements between registers 1 and 2 on $P\otimes P$. Only $h=0,2,4$ occur. These are the other three variables. Tracing each $G_i$ over register 3 gives respectively $4/3$ and $2/3$ times the pair symmetric projector, zero twice, and 6 times the pair antisymmetric projector. Since $X+Y$ uses identity on register 3, we have $x_w+y_w=0$ when 2 or 3 occurs; otherwise, writing $n_j$ for the symbol counts and $h=n_4$ even,
$$
 x_w+y_w=(4/3)^{n_0}(2/3)^{n_1}6^h\mu_h/\binom4h .
$$
The denominator comes from site averaging.

For a two-row table $D$, denote by $f_j(D)$ the sum of entries of $D^{\otimes4}x$ indexed by bit strings of weight $j$. The rows below expand the plus and minus projectors of $F_{12}$ and $F_{13}$ in $G$:
$$
 D_{12}=\frac13\begin{pmatrix}3&3&0&0&0\\0&0&0&0&1\end{pmatrix},
 \qquad
 D_{13}=\frac1{12}\begin{pmatrix}12&3&3&3&3\\0&9&-3&-3&1\end{pmatrix}.
$$
Thus $e_h=f_h(D_{12})-k\mu_h=0$ at $h=0,2,4$. Put $c_j=f_j(D_{13})$, so $\sum c_j=k$.

## Reading the identity

The trace of the product of the $F_{13}$ on a subset of sites against the original input $P\otimes P\otimes E$ is the overlap of those marginals of $P,E$. This is the swap trace formula, obtained by expanding in a product basis. The sum over all subsets of size $j$ therefore gives $\operatorname{Tr}(ER_j(P))$ even after the two averages. In the sector with $l$ minus signs, the summed swaps have eigenvalue the coefficient of $z^j$ in $(1+z)^{4-l}(1-z)^l$. This gives
$$
 d_4=\sum_h\mu_h-\sum_l(-1)^l c_l,\qquad
 d_2=3d_4+8c_2,\qquad
 d_3=3d_4+4c_2-4c_3+8c_4,
$$
where $\sum_h\mu_h=1$. In particular $d_2\ge0$.

For the 15 rows $(b_i,v_i)$ at rank $k$, let $q_i$ be $v_i^\mathsf{T}Bv_i$ on the indicated block $b_i$. Solve over the rationals for an identity on all 20 formal coordinates,
$$
 d_3=\sum_{h=0,2,4}\lambda_h e_h-rd_2+\sum_{i=1}^{15}a_iq_i.
$$
The checker finds $0<r\le r_k$ and all $a_i>0$, verifying every coefficient by resubstitution. This proves the required comparison. The multipliers on the equality constraints have no sign restriction. The [search](search.py) used numerical conic optimization in the kernels at product equality and a linear program over candidate integer directions. Neither convergence nor optimality of that search is used.

The independent check eliminates the $\mu_h$ using register 3: replacing $E$ by $I$ in an expectation is equivalent to replacing the tested observable by its partial trace over register 3 tensored with identity, divided by $k$. The second program works directly with the swaps for $R_j$, multiplies all identities by $k$, uses a common factor 36 per site for integer arithmetic, averages up to a common factor over site permutations and transpose, and discards terms of odd parity on either side. It solves on 16 independent equations for the ratio and 15 weights, then compares all $5^4$ entries for each rank.
