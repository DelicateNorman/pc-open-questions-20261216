# An explicit shift using seven sites

Here is an upper certificate for $W$ in the [statement](statement.md). Everything is on the unit time interval. Take the [22 integers](pulse.json) divided by the listed scale $S$. In order, use entries 0–7, 7–14, 14–21 as the Bernstein coefficients of three degree-seven polynomials $h_0,h_1,h_2$. Put $H(j+x)=h_j(x)$ for $0\le x\le1$, $0\le j\le2$. It is continuous, strictly increasing from 0 to 1 (the integer list is strictly increasing), with strictly positive one-sided derivatives. Define
$$
 A(v)=\tfrac12 H(v)^2\quad(0\le v\le3),\qquad
 A(v)=1-A(6-v)\quad(3<v\le6)
$$
and extend by 0 and 1 outside. For $0\le t\le1$ put
$$
 P_i(t)=A(i+1-t),\quad p_i=P_i-P_{i-1},\quad x_i=\sqrt{p_i}
 \qquad(0\le i\le6).
$$
Use $P_{-1}=0$. Then $P_6=1$, $p_6(0)=p_0(1)=0$, $p_i(1)=p_{i-1}(0)$ for $1\le i\le6$. This is a unit vector moving precisely one site. All masses are positive in the open interval. At the two vanishing endpoints the relevant square roots reduce to $H/\sqrt 2$ on a local argument, so the state is absolutely continuous.

Flux through cut $i$ is $-\dot P_i$. Use $u_i=-\dot P_i/(2\sqrt{p_i p_{i+1}})$ for $0<t<1$ and assign zero at the endpoints. Subtract successive fluxes and divide by $2x_i$ to get the required equation almost everywhere. The apparent singularity at the empty outer site cancels in the action.

## Exact integral enclosure

In the coordinate $v=1-t$, write $B_j(v)=S h_j(v)$ (integer power coefficients), $D_j=B_j^2-B_{j-1}^2$ for $0\le j\le2$, $B_{-1}=0$, and $D_3=2S^2-B_2(v)^2-B_2(1-v)^2$. Then $D_j/(2S^2)$ gives the first four masses. Reflection of space and time exchanges the first and last three cuts, so the action is the integral from zero to one of
$$
 \frac{2(B'_0)^2}{D_1}
 +\sum_{j=1}^2\frac{2 B_j^2(B'_j)^2}{D_jD_{j+1}} .
$$
All denominators displayed are strictly positive on the closed interval, including $D_3$ since both central arguments cannot attain the maximum simultaneously. Only the strength of the integral estimate, not any necessary optimality equation, is used.

For each term, [verify.py](verify.py) substitutes $v=(j+x)/s$ on a dyadic subinterval, multiplying the two polynomials by the same power of $s$ to keep their coefficients integral. Call them $a,b$. If $b_0-\sum_{k>0}|b_k|>0$ it is a uniform denominator lower bound. Find a quotient polynomial $U$ by Taylor division through degree 15 at zero. The code holds the residual $a-bU$ multiplied by a power of $b_0$; at step $k$ subtract the next monomial times $b$ with enough scaling to clear its denominator. Integrate $U$ exactly. The sum of absolute coefficients of the **unscaled** residual divided by the lower bound, then by $s$, bounds the integral error. Otherwise subdivide. Each partial interval is rounded out to multiples of $10^{-16}$.

The action lies between $1.2775941380618098$ and $1.2775941380620052$. Its square root bounds the length from above by Cauchy-Schwarz, giving $W<1.130308$. This does not assert constant speed, nor that the displayed action is minimal. [independent.py](independent.py) uses all six cuts separately and integrates with complex balls.
