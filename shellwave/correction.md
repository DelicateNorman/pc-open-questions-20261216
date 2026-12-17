# Robustness of exact transfer

Here is an endpoint correction argument for the [open chain](statement.md). Work on $[0,1]$, with controls in the real Hilbert space $L^2([0,1];\mathbb R^n)$. Write $\Phi(u)$ for the endpoint from $e_0$. Suppose $\|u\|_2\le M$, $M\ge1$, and $\|\Phi(u)-e_n\|\le\epsilon\le1/(128M^2)$. Then a control reaching $e_n$ exactly has norm at most $M+4M\epsilon$.

## An ordering identity

Let $x$ be the trajectory. For any unit $z\perp x(1)$ solve the same equation backwards with $y(1)=z$. Norms and orthogonality are preserved. Set
$$
 B=\sum_{i,j}\operatorname{sgn}(i-j)x_i^2 y_j^2,\qquad
 W_i=x_i y_{i+1}-x_{i+1} y_i .
$$
Each edge moves signed probability current $2u_i x_i x_{i+1}$ from $i$ to $i+1$, and similarly for $y$. Its contribution to $\dot B$ is
$$
 2u_i[x_i x_{i+1}(y_i^2+y_{i+1}^2)-y_i y_{i+1}(x_i^2+x_{i+1}^2)]
 =2u_i W_i(x_{i+1}y_{i+1}-x_i y_i).
$$
At the start $B=-1$. At the end $B\ge1-3\epsilon^2$ since $x_n^2\ge1-\epsilon^2$ and $y_n^2\le\epsilon^2$. The final factor in parentheses has absolute value at most one by Cauchy-Schwarz. Hence $1\le2M\|W\|_2$.

By variation of constants, $z\cdot D\Phi(u)h=\int W\cdot h$. Thus the adjoint of the endpoint derivative on the tangent space is bounded below by $1/(2M)$. A right inverse $R$ into the control space exists with norm at most $2M$, for example by singular value decomposition.

## Correction

The derivative of the endpoint map has Lipschitz constant at most 2. Indeed skew propagators have norm one. The second derivative consists of two ordered integrals with one generator for each variation; their norms are bounded in sum by integrating $2\|h(s)\|\|k(t)\|$ over the square, hence at most $2\|h\|_2\|k\|_2$. Differentiation follows from the convergent time-ordered expansion for integrable matrix coefficients.

Let $P$ project onto $x(1)^\perp$. On its ball of radius $2\epsilon$ solve
$$
 P(\Phi(u+R v)-e_n)=0
$$
by subtracting the left side from $v$. This iteration moves zero by at most $\epsilon$, and its derivative has norm at most $2\|R\|^2\cdot 2\epsilon\le1/8$, so it contracts the ball into itself. The controlled endpoint is within $4\sqrt2 M\epsilon$ of $x(1)$ by the analogous first derivative bound. Both it and the target thus have positive dot product with $x(1)$ and are unit vectors with the same projection; they agree. The norm estimate follows.

In particular, for paths of length $O(n)$ with endpoint error $o(n^{-2})$, constant-speed reparametrization and correction give exact transfer at additional length $o(1)$. This statement is dimension-uniform. It does not promote a ring with different boundary conditions to an open chain.
