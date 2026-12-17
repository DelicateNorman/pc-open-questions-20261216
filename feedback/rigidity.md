# Rigidity in two classes, even for one readout

For every $n\ge2$ in the [question](statement.md), each of the following first integrals on an open box of positive conductances is a constant plus a multiple of $M=\|g\|^2/2$:

* any polynomial of degree at most two, **including cross terms**;
* any sum of $C^1$ functions of individual conductances.

Only $X=\nabla x_1$ is needed for these statements. This is an important limitation: one nonzero vector field certainly has many other local smooth first integrals.

## Coordinates and a pole test

Let $a,b$ be the conductances to 1 and 0, and $c_{ij}$ the others. Use the invertible linear coordinates
$$
 K=\operatorname{diag}(a+b)+L(c),\qquad y=a-b.
$$
The matrix $K$ ranges over an open subset of the symmetric matrices. The centered response $2x-{\bf1}$ equals $K^{-1}y$ since $K{\bf1}=a+b$. In these coordinates the original Euclidean squared norm is
$$
 \langle K,K\rangle_*+\tfrac12 y^Ty,\qquad
 \langle K,H\rangle_*=\tfrac12 (K{\bf1})^T(H{\bf1})+\sum_{i<j}K_{ij}H_{ij}.
$$
Let $(D,t)$ denote the variation of $(K,y)$ induced by the **Euclidean gradient in the original conductances** of a proposed integral. Orthogonality to $X$ says
$$
 e_1^T R(t-D R y)=0,\qquad R=K^{-1}. \tag{1}
$$
For polynomial variations, clearing denominators extends this identity from any open box to all variables. Different homogeneous degrees of the variation separate by scaling $g$. For a constant variation, setting $y=0$ gives $t=0$ by varying $R$ over symmetric matrices. Then varying $y$ gives $e_1^T R D=0$ for all invertible symmetric $R$, hence $D=0$.

For polynomial variations, at any symmetric rank $n-1$ matrix with kernel spanned by $q$, its adjugate is a nonzero multiple of $qq^T$. Multiplying (1) by $\det(K)^2$ and specializing gives
$$
 q^T D(K,y)q=0 \quad(q_1\ne0) \tag{2}
$$
for all $y$, first when $q^Ty\ne0$ and then by continuity.

## Symmetric linear variations

For a homogeneous quadratic integral, write $D=L(K)+B(y)$ and $t=N(K)+Ty$ with linear maps. The part of (1) quadratic in $y$ gives $e_1^T R B(y)R y=0$ identically in $R$. Taking $R=qq^T$ gives $B(y)=0$ for every $y$: the two scalar factors $q_1,q^Ty$ can be canceled for fixed nonzero $y$ in the polynomial ring. By self-adjointness of the gradient map in the displayed metric, $N=0$ and $T=T^T$.

The part linear in $y$ becomes
$$
 e_1^T R E(K)=0,\qquad E(K)=L(K)-TK.
$$
Here is an elementary argument that $E(K)=KU$ for a constant matrix $U$. For any column $d(K)$ of $E(K)$, clearing one determinant and using the same adjugate argument gives $q^Td(K)=0$ if $Kq=0$ and $K$ has rank $n-1$, initially for $q_1\ne0$. Rotate both $K$ and $q$ by arbitrarily small orthogonal transformations to remove that exception. For fixed $q$ approximate any symmetric matrix killing $q$ by matrices invertible on its orthogonal complement and still killing $q$.

Thus $d(zz^T)$ is parallel to $z$ for every $z$. Its component $i$ vanishes on $z_i=0$, so is $z_i$ times a linear form. Parallelism makes those forms identical. Therefore $d(zz^T)=zz^T u$ for fixed $u$, and rank-one matrices span. This proves the claim, with $e_1^T U=0$ by the original identity.

Symmetry of $L(K)=TK+KU$ means $(T-U^T)K$ is symmetric for all symmetric $K$. Taking $K=I$ first shows that $T-U^T$ is symmetric; commuting with every symmetric matrix then makes it scalar (test diagonal matrices and symmetric elementary pairs). Consequently
$$
 L(K)=TK+KT+\lambda K,\qquad U=T+\lambda I.
$$
Use self-adjointness of $L$ in $\langle\cdot,\cdot\rangle_*$. For $i\ne j$, put $H=(e_i-e_j)(e_i-e_j)^T$, $E_i=e_ie_i^T$ and $\rho=T{\bf1}$. Then
$$
 -T_{ij}=\langle L(E_i),H\rangle_*=\langle E_i,L(H)\rangle_*=(\rho_i-\rho_j)/2.
$$
Exchanging $i,j$ forces $T_{ij}=0$ and $\rho_i=\rho_j$. Hence $T=\tau I$, and $e_1^TU=0$ gives $\lambda=-\tau$. Both blocks act by $\tau$. In original coordinates the gradient is $\tau g$, as claimed.

## Sums over edges

Here the gradient entries are $u_e(g_e)$. Use the one-variable bootstrap of Dangol [2, Lemma 3], with a detail for our fixed input and single readout. All partial derivatives of $x_1$ are nonzero as rational functions. To see this, fix the sums $a+b$ and vary $a$ to make any given edge drop nonzero. The feedback potential $R e_1$ can have all entries nonzero and distinct: take a star from 1 to each other interior node with distinct positive link conductances, all $a_i+b_i=1$. The satellite responses are distinct fractions $c_{1i}/(1+c_{1i})$ of the central one. Perturb the missing links. The derivative is the product of the two drops up to sign.

Freeze all but $g_e$ within the box so $\partial_e x_1$ is nonzero somewhere on that line. Both Cramer numerator and denominator for $x_1$ are affine in each conductance separately, since each update of the coefficient matrix, including the replaced column, is rank one or zero. Multiply $\sum_f u_f\partial_f x_1=0$ by $\det(K)^2$. The coefficient of $u_e$ is constant and nonzero along the line. Every other term has degree at most two in $g_e$. Thus $u_e$ is a polynomial of degree at most two on its interval. Separate degrees. The constant and linear cases were settled above.

For the remaining term let the gradients be $A_i a_i^2,B_i b_i^2,C_{ij}c_{ij}^2$ with constant coefficients. Fix a vector $q$ with nonzero distinct components. Set $Kq=0$ by taking
$$
 a_i+b_i=-\sum_{j\ne i} c_{ij}(q_i-q_j)/q_i.
$$
With this choice (2) holds for all $c$: rank $n-1$ holds on a dense set since $\operatorname{diag}(q)K\operatorname{diag}(q)$ is a Laplacian with weights $q_i q_j c_{ij}$, which can all be chosen positive. Thus
$$
 0=\sum_i q_i^2(A_i a_i^2+B_i b_i^2)+\sum_{i<j}(q_i-q_j)^2 C_{ij}c_{ij}^2 .
$$
The $y_i^2$ coefficient gives $A_i+B_i=0$. The $y_i$ coefficient then gives $A_i=0$, since $a_i+b_i$ is not identically zero for $n\ge2$. The independent squares $c_{ij}^2$ force $C_{ij}=0$. This finishes the proof within these classes. No claim about other network topologies or the full conjecture of [2] is used.
