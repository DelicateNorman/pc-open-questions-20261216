# Equivalent inequality for a triple of positive matrices

All matrices below are finite. Let $A_1,A_2,A_3$ be Hermitian positive definite of the same dimension, $\sum_i A_i=3I$, and set
$$
 g=3\log\det\left(I+\sum_i A_i^{-1}\right)
   +2\sum_i\log\det A_i -2\sum_i\log\det(3I-A_i).
$$
The proposed physical criterion is equivalent to $g\ge0$, with equality precisely when all $(A_i-I)^2$ are equal.

To see this, first take the normalized three-party $X$ of [replica.md](replica.md), and write $H$ for the block diagonal of $X^{-1}$. Schur complementation gives
$$
 \det (C_i(X)/2)=\det X\ \det[(I+3H_{ii})/4].
$$
Indeed if $I-L$ is the Schur complement on party $i$, its inverse is $H_{ii}$, and after halving the incident blocks the complement is $I-L/4$. Thus
$$
 Q(X)=\frac{\det(3I-X)^2}{(\det X)^2\det(I+3H)}.
$$
Take $A_i$ to be the conjugates of $X$ by the three powers of the phase matrix with cube roots on the three parties. Their sum is $3I$ and their inverses sum to $3H$. Then $g=-3\log Q(X)$ and equality of the three centered squares means precisely that $(X-I)^2$ is block diagonal.

Conversely conjugate $\mathrm{diag}(A_1,A_2,A_3)$ by the order-three unitary Fourier matrix on the block index. The resulting Hermitian $X$ has identity diagonal blocks and $H_{ii}=\sum_j A_j^{-1}/3$. Hence $\log Q(X)=-g$ by the same determinant identity. Its centered square is block diagonal exactly when the two nonconstant Fourier coefficients of the three centered squares vanish, i.e. when the squares agree. Realify each block by replacing complex scalars $a+ib$ by the blocks $[a,-b;b,a]$ in real coordinates. This preserves products and positive definiteness and squares all positive Hermitian determinants. The result is an allowed real precision with $12G=-2g$. Thus a counterexample in this matrix formulation gives a physical counterexample and vice versa.

### Proven subcases

If the centered squares are equal to $L$, then $L$ commutes with each $A_i$. On a positive eigenspace with eigenvalue $r^2$, $A_i=I+rS_i$ with self-adjoint involutions summing to zero. For any two, $S_i S_j+S_j S_i=-I$ since their sum squares to $I$. The invertible difference of the other two anticommutes with $S_i$ (its square is $3I$), so the multiplicities of the two signs are equal and $r<1$. The inverse sum on the eigenspace is $3I/(1-r^2)$. Per pair of signs, the determinants of $A_i$ and $3I-A_i$ are $1-r^2$ and $4-r^2$ respectively, proving $g=0$. On the kernel of $L$ all three matrices equal the identity and contribute zero.

For commuting triples diagonalize simultaneously. With $a+b+c=3$, $p=ab+bc+ca$, $u=abc$, positivity of the scalar gap is equivalent to
$$
 (p+u)^3-u(3p-u)^2=p(p-3u)^2\ge0 .
$$
Here $p/u=1/a+1/b+1/c\ge3$ with equality only at $a=b=c=1$. This gives the sharp statement in this class.

### Two-dimensional matrices with a common trace or a common determinant

Write $a_i=\det A_i$, $t_i=\mathrm{tr}\, A_i$, $b_i=9-3t_i+a_i=\det(3I-A_i)$, $p=\prod a_i$ and $R=p\det(I+\sum A_i^{-1})$. Directly,
$$
 R=p+\sum_i (t_i-1)a_j a_k+\sum_i a_i b_i
$$
where $\{j,k\}$ is complementary to $i$. Indeed the determinant of a two-by-two sum has singleton contributions and polarized pair contributions. For $A_i^{-1},A_j^{-1}$ the latter is $(b_k-a_i-a_j)/(a_i a_j)$, since the adjugate is linear in dimension two. Include the identity and collect terms. We need $R^3\ge p(\prod b_i)^2$.

If $a_i=a$, then $\sum t_i=6$, $\sum b_i=3(a+3)$ and $R=a(a+3)^2$, so AM-GM suffices with equality only at constant $b_i$, i.e. $t_i=2$.

If $t_i=2$, set $m=\sum a_i/3\le1$ and $u=p^{1/3}\le m$. The quadratic sum $\sum a_i^2+\sum_{i<j}a_i a_j$ is at least $6m^2$. Hence
$$
 R\ge u^3+6m^2+9m\ge u(m+3)^2\ge u(\prod b_i)^{2/3}.
$$
For the middle step use that $x(m+3)^2-x^3$ is strictly increasing on $[0,m]$. Equality requires all $a_i$ equal. When both trace and determinant are constant, Cayley–Hamilton gives $(A_i-I)^2=(1-a)I$ as required.
