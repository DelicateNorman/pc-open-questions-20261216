# A cyclic example: rank three in dimension ten

This is a lower bound for the [sharp constant](statement.md), not an optimality claim. It uses a different construction from the integer spanning spaces in [2]. We use the Gram and commutator description in [3, Lemma 1], recalled below. Numbers in brackets refer to the [sources](statement.md).

## Block Gram representation

In chord order $A_i=P_{2i}$ the nonzero overlaps are allowed only on the edges $i,i+1$ of the cycle. Give the five diagonal blocks of $G$ value $I_3$ and set $G_{i,i+1}=X$ including $G_{4,0}$, with transpose on the reverse edge and zeros elsewhere. Take
$$
 X=\begin{pmatrix}a&\sqrt r&0\\-\sqrt r&-1/2&\sqrt q\\0&-\sqrt q&b\end{pmatrix},
 \qquad a=\frac{53031}{100000},\quad b=\frac{309}{4000},
$$
$$
 r=\frac{(2b-1)(a^2+a-1)}{2(a-b)},\qquad q=\frac{(1-2a)(b^2+b-1)}{2(a-b)}.
$$
Both radicands are positive. The parameters make the determinants of both nonconstant mode types vanish. Specifically, the Fourier blocks are $I+\zeta X+\bar\zeta X^\top$ for $\zeta^5=1$. With $c=\operatorname{Re}\zeta$ the diagonal entries are $u=1+2ca,\ v=1-c,\ w=1+2cb$ and the determinant is
$$
 u v w-4(1-c^2)(u q+w r).
$$
At $c=1$ the matrix is diagonal of rank two. For other modes $4c^2+2c-1=0$; the determinant polynomial has zero remainder modulo this quadratic. Since $-0.81<c<0.31$, the two outer diagonal entries are positive and their mutual off-diagonal entry is zero. The remaining Schur complement vanishes. Thus $G$ is positive semidefinite of rank ten.

Write $G=U^*U$ with ten rows in $U$ and partition $U$ into isometries $U_i$ of three columns each. Then $A_i=U_iU_i^*$ are the required projections and $\sum A_i=UU^*$ has the same nonzero eigenvalues as $G$. In particular $L=1+2a$ is an eigenvalue in the constant mode. It is the largest: $L>1+2b$ and for each nonconstant mode let
$$
 h=u+v+w,\qquad k=uv+vw+uw-4(1-c^2)(q+r).
$$
The nonzero eigenvalues solve $x^2-hx+k=0$. Both $2L-h$ and $L^2-hL+k$, reduced modulo $4c^2+2c-1$, are affine and positive at $-0.81,0.31$, hence positive at both roots. Thus $L$ is above both mode eigenvalues and $V=3031/50000$.

## The scores

For projections $A,B$ write $B$ in blocks for the range and kernel of $A$ with top row $(E,F)$. The commutator has off-diagonal blocks $F,-F^*$ and zero diagonal. By $B^2=B$, its squared norm is $\|FF^*\|=\|E-E^2\|$. For $A_i,A_{i+1}$, $E=XX^*$ in the isometric frame. Thus all scores are the same and
$$
 M=t_i^2=\max_{s\in\operatorname{spec}(XX^*)} s(1-s).
$$
Left multiplication of $X$ by $\operatorname{diag}(1,-1,1)$ gives a symmetric matrix. Its three eigenvalues have squares $s$. [fourier.py](fourier.py) isolates all three roots of its rational cubic and encloses $s(1-s)$ using rational endpoints. It proves
$$
 1.06787183 < V/M < 1.06787185 .
$$
The upper end here applies only to this example.

## A second check using only rational matrices

[verify.py](verify.py) works on a broader class of real data, without any cyclic symmetry assumption. Real frames also give valid complex projectors. The JSON fields are:

- **metrics:** five positive definite frame Grams $D_i$, of sizes 1 through 8 for this checker.
- **edges:** five cross Grams $Y_i$ at $(i,i+1)$ with corresponding rectangular sizes. Reverse blocks are transposes; other off-diagonal blocks are zero.
- **test:** a nonzero vector $x$ on the direct sum of the frame coordinate spaces.
- **score_squared:** five upper bounds $b_i$ on $t_i^2$, in $[0,1/4]$.
- **claim:** positive threshold $C$ to beat strictly.

All scalar inputs are strings representing integers, finite decimals or fractions with positive denominator. The full Gram $G'$ must be positive semidefinite. For $D=\bigoplus_iD_i$, normalization gives $G=D^{-1/2}G'D^{-1/2}$. Testing on $D^{1/2}x$ gives the excess lower bound $v=x^\top G'x/(x^\top Dx)-2$.

Put $H_i=Y_iD_{i+1}^{-1}Y_i^\top$. Then $E=D_i^{-1/2}H_i D_i^{-1/2}$ in the score argument, so $t_i^2\le b_i$ is equivalent by congruence to
$$
 b_iD_i-H_i+H_iD_i^{-1}H_i\succeq0.
$$
Check semidefiniteness by exact Schur complements: a negative pivot fails and a zero pivot requires a zero row by the two-by-two minors. With $B=\max b_i b_{i+2}$ the checker requires $v>0$, $B>0$ and $v^2>C^2 B$. Thus $V>CM$; positivity of $M$ also follows from the [uniform bound](upper.md). This is a sufficient test, so rejection need not mean the claimed threshold is false.

For [witness.json](witness.json), [build.py](build.py) takes $D_i=\operatorname{diag}(1,r,rq)$ and $Y_i=D_i^{1/2}X D_i^{1/2}$, which are rational. With a repeated first basis vector and $b_i=0.056767112$ it suffices that
$$
 \frac{3031}{50000}>1.06787183\cdot 0.056767112.
$$
This check does not need the proof that the Rayleigh vector is maximizing.
