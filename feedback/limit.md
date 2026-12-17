# A lower bound uniform in the number of nodes

For the [stated network](statement.md), write $X=\nabla x_1$ and $Y=\nabla x_2$. We obtain generic rank at least $2n-2$. In fact the following list is generically independent, with $h=n-2$:
$$
 X,\quad Y,\quad \operatorname{ad}_X^jY\quad(1\le j\le 2h).
$$
Independence of the two gradients follows already by varying the input conductances in opposite pairs at fixed grounded matrix. So assume $h\ge1$.

## Two scales

Write the five conductances not incident to hidden nodes as $b$. Write all others as $\epsilon w$. Use an auxiliary boundary point of these coordinates: the output-to-output edge is zero, the two input conductances at each output sum to one, and the isolated output voltages are $v=1/3$ and $u=2/3$. Take $\delta=u-v$.

Use $a_i,b'_i,c_i,d_i$ for the four components of $w$ from hidden node $i$ to the high input, low input, first and second outputs respectively, and $l_{ij}$ for hidden links. For fixed output voltages $v,u$, put
$$
 S=\operatorname{diag}(a+b'+c+d)+L(l),\qquad
 z=(1-v)a-vb'+\delta d.
$$
Here $L$ is the ordinary weighted hidden Laplacian. The hidden voltages are $v{\bf1}+S^{-1}z$. We work near
$$
 a_i=v s_i,\quad b'_i=(1-v)s_i,\quad c=d=0,\quad l=0,
$$
with $s_i>0$ distinct. Thus $S$ is invertible. The zero links are only for taking a limit.

Eliminate the hidden voltages **using the actual two output voltages**. The remaining equations have a matrix equal to the original two-node grounded matrix plus $\epsilon$ times a matrix analytic in $w$ (it uses $S^{-1}$). The right side is also analytic. Thus each readout has an analytic expansion nearby, including derivatives:
$$
 x_i=x_i^0(b)+\epsilon f_i(b,w)+O(\epsilon^2), \qquad i=1,2 .
$$
At the specified value of $b$ that grounded matrix is the identity. The first correction is the current into each output through the weak edges divided by $\epsilon$, evaluated at the unperturbed voltages. Hence, at this $b$ for all nearby $w$,
$$
 f_1=c^T S^{-1}z,\qquad f_2=d^T(S^{-1}z-\delta{\bf1}).
$$

## Transport

Push forward the original vector fields to $(b,w)$ coordinates and multiply each by $\epsilon$. For the first field the resulting components are
$$
 \left(\epsilon\nabla_b x_1^0+O(\epsilon^2),\ \nabla_w f_1+O(\epsilon)\right),
$$
and likewise for the second. The $b$ component of **every** bracket of length at least two is $O(\epsilon^2)$: the leading horizontal coefficients are independent of $w$, so differentiation along the fast coordinates kills them. This persists under further bracketing by analyticity. The leading $w$ components are the corresponding brackets of $A=\nabla_w f_1$ and $B=\nabla_w f_2$ at fixed $b$.

At our base point $A=0$, $B=-\delta\sum_i e_{d_i}$. Since both $c$ and $z$ vanish there,
$$
 H=DA=\sum_i s_i^{-1}(e_{c_i}r_i^T+r_i e_{c_i}^T),
 \quad r_i=(1-v)e_{a_i}-v e_{b'_i}+\delta e_{d_i}.
$$
Write $r=\|r_i\|$. On each plane spanned by $e_{c_i},r_i$ the two eigenvalues are $\pm r/s_i$. They are nonzero and pairwise distinct over all planes. The projection of $B$ on every corresponding eigenvector is nonzero since $B\cdot r_i=-\delta^2$. With $[A,B]=DB\,A-DA\,B$, the leading bracket values are $(-H)^j B$. For $j=1,\ldots,2h$ these are independent by the Vandermonde determinant (the first powers cost only nonzero factors).

Finally divide the five $b$ rows of the evaluation matrix by $\epsilon$, **after** computing the brackets. In the limit, the first two columns project there to the two independent output gradients on the isolated core, and all bracket columns project to zero there. This proves independence for small positive $\epsilon$ by continuity. Coordinate change, constant scaling of fields and row scaling are invertible for each such $\epsilon$. Keeping it fixed, perturb all zero links to strictly positive conductances. A nonzero rational minor gives generic independence. This argument does not control the rest of the tangent space, in particular the hidden links in the leading Hessian.
