# Why the zero criterion would also fix the sign

Use $g$ from [the matrix reduction](triple.md) on a ray $A_i=I+tH_i$, with $H_i=H_i^\dagger$, $\sum_i H_i=0$, and write $P_j=\sum_i H_i^j$. At fixed matrices as $t\to0$,
$$
 g(t)=\frac{3t^4}{32}\sum_{i<j}\|H_i^2-H_j^2\|_F^2+O(t^5).
$$
Indeed $I+\sum_i A_i^{-1}=4I+t^2P_2-t^3P_3+t^4P_4+O(t^5)$. Use the convergent trace-log expansion near identity, with the constant factors $4$ and $2$ cancelling in $g$. Orders two and three cancel. The first term of $g$ contributes $3\operatorname{tr}(P_4/4-P_2^2/32)$ at fourth order, the other terms $-15\operatorname{tr}(P_4)/32$. The displayed norm identity follows by expanding and taking traces, with no commutativity assumption.

This proves strictness sufficiently near the origin along each fixed ray with unequal squares. It gives no uniform radius as the ray approaches equality. Conversely on such a ray leading to a positive definite triple at $t=1$, every $0<t\le1$ is admissible and has unequal centered squares. A negative $g(1)$ would force an extra zero on the ray by continuity. Thus just excluding non-triangle zeros already implies the sharp sign assertion. The same argument works in the physical formulation via the two-way construction. The interpolation is on positive definite matrices, not on a supposed convex set of pure covariances.
