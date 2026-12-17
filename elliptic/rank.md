# When the shifted matrix has low rank

Use [the notation and parity identities](arithmetic.md). If $\operatorname{rank} C<16$ then
$$
 128\mid p_4,\qquad 128\mid p_5,\qquad 256\mid p_6.
$$

First, this rank condition implies $w=0$. Reduce entries of $C$ modulo $1+i$. The all-plus sum including identity was divisible by four. Thus only a scalar matrix and the flips in $E$ remain. Each $P_{(x,z)}$ becomes translation by $x$ on the 32 binary basis indices. The resulting matrix represents multiplication in the group algebra
$$
 \mathbb F_2[\mathbb F_2^5]\simeq
 \mathbb F_2[y_0,\ldots,y_4]/(y_0^2,\ldots,y_4^2),
$$
where $y_j$ is one plus the $j$th basis translation. The degree-one coefficients are the five flip-mask bits of $w$. A nonzero constant coefficient makes this element a unit. With constant coefficient zero but some linear coefficient one, multiplication has rank at least 16: write the element as $b+y_j c$ with $b,c$ independent of $y_j$ and $c$ a unit. Products with the 16 monomials omitting $y_j$ are independent by their $y_j$ components. Rank cannot increase upon reduction. Hence the flip-mask part of $w$ vanishes.

Conjugate by the tensor product of the five Hadamards. This swaps the two masks and preserves $S$, with an additional minus for odd numbers of $Y$ factors. The binary sum of labels in $S$ having a $Y$ on any specified bit is zero: each coordinate of the sum is the sum over ten bits of a polynomial of degree at most five (multiply the coordinate by $1+Q$ and the two bits selecting $Y$). Such sums vanish modulo two. The additional signs therefore do not affect the swapped $w$. Rank, line violations and shift are unchanged under this conjugation with its induced reassignment. Applying the same argument gives vanishing of the other mask.

Since $w=0$, $T=C^2/2$ has integer Pauli coefficients. For any singular Hermitian matrix $V$ with integer Pauli coefficients, $V^2$ has even coefficients: all nonscalar coefficients are even by cancellation, and an odd scalar would imply $V^2=I$ modulo $1+i$, impossible for a singular matrix. Thus the sum of the coefficients of $V$ is even as well (its parity equals that of the scalar coefficient of $V^2$).

Apply this observation first to $T$, then to $U=T^2/2$, also singular with integer Pauli coefficients. All powers of $T$ are supported on the identity and $S$, so the scalar coefficient of $CU$ is integral: that of $(2C)U$ is even by the dot product and the even coefficient sum of $U$. The identities
$$
 C^4=8U,\qquad C^5=8CU,\qquad C^6=16TU
$$
now give the three asserted divisibilities on multiplying the scalar coefficients by 16.

For a Hermitian matrix the rank counts nonzero eigenvalues with multiplicity. In the paired polynomial $F(t)=t^{16}+e_1t^{15}+\cdots+e_{16}$, this rank is twice the largest index of a nonzero coefficient (set $e_0=1$). The extra checks thus apply if all $e_8,\ldots,e_{16}$ vanish.
