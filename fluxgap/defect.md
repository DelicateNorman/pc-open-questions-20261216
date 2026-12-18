# Quantifying the binary obstruction

For even $n\ge8$, set $Q=2^n$ and $k_x=\dim R_x$ for nonzero $x$. Call $x$ exceptional if $k_x\ge4$. Define
$$
 d_x=(2^{k_x-2}-1)/3,\qquad D=\sum_{x\ne0}d_x,\qquad
 D_H=\sum_{0\ne x\in H}d_x
$$
for a hyperplane $H$. By parity of alternating rank these are integers. In the [rank formula](statement.md),
$$
 r=5Q-4+12D.
$$
Modulo four, $d_x$ is one for an exceptional vector and zero otherwise.

## Hyperplane count

Count singular lines of the ambient form. At $x$ there are $2^{k_x-1}-1=1+6d_x$, hence the total is $L=(Q-1)/3+2D$. Let $L_H$ count **ambient** singular lines contained in $H$. Since every other line meets $H$ in one nonzero vector,
$$
 L+2L_H=Q/2-1+6D_H,\qquad L_H=(Q-4)/12+3D_H-D .
$$
For $x\in H$ let $h_x$ denote the radical dimension for the **restricted** form on $H$, and $e_x=(2^{h_x-1}-1)/3$. If $R_x\subset H$ then $h_x=k_x+1$, so $e_x=4d_x+1$. Otherwise $h_x=k_x-1$ and $e_x=d_x$. These follow by restricting the alternating form modulo its radical: one either restricts the nondegenerate quotient to a hyperplane or still maps onto that quotient. The number of ambient singular lines in $H$ through $x$ is respectively $1+6d_x$ or $3d_x$, in both cases $e_x+2d_x$. Hence
$$
 \sum_{0\ne x\in H}e_x=3L_H-2D_H=Q/4-1+7D_H-3D.
$$

The left hand side is $-1$ modulo four. Indeed $e_x$ is one modulo four exactly when $h_x\ge3$, and otherwise zero. The indicator of $h_x=1$ on $H$ is the scalar Pfaffian polynomial from [the parity proof](parity.md), of degree $(n-4)/2$ and zero at zero. Its weight is divisible by four: write it as a binary sum of square-free monomials. As an integer sum modulo four this is the sum of their indicators minus twice the sum of pairwise products. Each monomial uses at most $n-3$ variables and each pair at most $n-4$, out of $n-1$, which suffices by counting free variables. It follows that
$$
 D-D_H\equiv0\pmod4.
$$

## Consequences

By [parity](parity.md) the exceptional set has odd size $b$. The binary linear code obtained by evaluating all linear functionals on that set has all weights divisible by four, since each nonzero functional counts the exceptional vectors outside a hyperplane. It is self-orthogonal by the weight formula for sums. If its dimension is $s$, then $s\le b/2$, but $b\le 2^s-1$ since its columns in a generator matrix are nonzero and distinct. This excludes $b=1,3,5$, so $D\ge b\ge7$.

There is also a useful congruence from counting triples, in the spirit of Cardinali, Giuzzi and Pasini [2, Theorem 1.7]. Exactly $(Q^2-r)Q/2$ ordered triples have nonzero evaluation under the alternating 3-form. They come in complete sets of ordered bases of three-spaces, of size $168$. Thus $r\equiv Q^2\pmod7$. If $n\equiv4\pmod6$, then $Q\equiv2\pmod7$ and $D\equiv1\pmod7$. Together with oddness and $D\ge7$ this gives $D\ge15$, in particular $r\ge5296$ at $n=10$. Neither estimate implies a positive **relative** gap in high dimension.
