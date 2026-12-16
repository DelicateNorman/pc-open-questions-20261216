# Transverse matching at every fixed finite order

References are numbered as in [the question](statement.md). We use only the characteristic endpoint problem. For $m=0$ this is the seed reduction of [1, Propositions 2.2–2.4, Lemma 4.2]. For $m\ge0$ see [3, (2)–(9), §2.2] and [4, §2, Propositions 1 and 2] at zero cosmological constant. The argument below spells out the finite transport and its parity, to avoid assuming a massive existence theorem from the massless one.

## Equations and endpoint conditions

Let $E=\Omega^2=\exp L$, $ds^2=-E\,dU\,dV+r^2d\omega^2$ with unit round angular metric. Write the potential as $A\,dU$, so $A$ is a component, not a derivative. Let $\Phi$ be the complex field, $B=(\partial_U+i e A)\Phi$, $C=\partial_V\Phi$. In these conventions
$$
\begin{aligned}
Q_V&=e r^2\operatorname{Im}(\Phi\overline C),&
Q_U&=-e r^2\operatorname{Im}(\Phi\overline B),&
\partial_V A&=-EQ/(2r^2),\\
r_{VV}&=L_V r_V-r|C|^2,&
r_{UU}&=L_U r_U-r|B|^2 .
\end{aligned}
$$

The mixed equations are
$$
\begin{aligned}
r_{UV}&=-r_Ur_V/r+E(-1+Q^2/r^2+m^2r^2|\Phi|^2)/(4r),\\
L_{UV}&=2r_Ur_V/r^2+E(1-2Q^2/r^2)/(2r^2)-2\operatorname{Re}(B\overline C),\\
(\partial_U+i e A) C&=-(r_U C+r_V B)/r+(i e Q/r^2-m^2)E\Phi/4 .
\end{aligned}
$$
In particular $\partial_V B$ is given by the last right-hand side with the sign of $i e Q$ reversed, using $\partial_V A$.

On $U=0$, $0\le V\le1$, use $L=0$ and the [matched](matching.md) $\Phi=\phi$, $r$, $Q$. Take $A(0,0)=0$ and integrate $\partial_V A$. At $(0,0)$ give all pure $U$ jets of flat data:
$$
r_U=-1/(4p(0)),\quad \partial_U^j r=0\ (j\ge2),\qquad
\partial_U^j (L,A,\Phi,Q)=0\ (j\ge0).
$$
Indeed $r=r(0)+p(0)V-U/(4p(0))$ with lapse one describes a Minkowski sphere in a rescaled gauge. The outgoing trace is flat near the initial end. The mixed equation for $r$ gives $(-4rr_U)'=1-Q^2/r^2-m^2r^2|\phi|^2$ on the cone; this is exactly the equation used for $D$. The condition $D>0$ excludes the wrong sign of $r_U$.

## A triangular calculation

A subscript $[j]$ denotes the $j$th ordinary $U$ derivative on the cone, starting at $[0]$ for the trace. At level $j\ge1$, proceed in this order:

1. Apply $\partial_U^{j-1}$ to the mixed radius equation. This is a linear ODE in $V$ for $r_{[j]}$ with coefficient $-r_V/r$ and known source.
2. Apply the same derivative to the mixed scalar equation. The left side contains $\partial_V\Phi_{[j]}$ plus known terms. The only unknown on the right is $-r_V\Phi_{[j]}/r$. In particular, $A_{[j-1]}$ is already known.
3. Now the equation for $\partial_V L_{[j]}$ has known right side. Find $Q_{[j]}$ algebraically by differentiating the $U$ Maxwell equation $j-1$ times, then obtain $A_{[j]}$ by integrating the $j$th derivative of $\partial_V A$.

For consistency, the two Maxwell expressions have equal mixed derivatives: differentiate the currents, use covariant derivatives inside neutral products, then insert the two scalar equations (the terms with $i e Q$ cancel). Define
$$
\mathcal R_U=r_{UU}-L_Ur_U+r|B|^2,\qquad
\mathcal R_V=r_{VV}-L_Vr_V+r|C|^2 .
$$
Substitution gives $\partial_V(r\mathcal R_U)=\partial_U(r\mathcal R_V)=0$. For instance the first expansion is
$$
r_V\mathcal R_U+r(\partial_U r_{UV}-L_{UV}r_U-L_Ur_{UV}+r_V|B|^2+2r\operatorname{Re}(\overline B\,\partial_V B)).
$$
The $Q_U$ term cancels the imaginary coupling term, and the derivative of $|\Phi|^2$ cancels the mass term. [algebra.py](algebra.py) checks the two polynomial identities after clearing denominators. The initial flat jets and tangential constraint therefore propagate. One may run the recursion to any additional finite depth needed for consistency of the metric derivatives.

All these ODEs have smooth coefficients for the constructed traces with $r>0$. For fixed parameters of the construction, all input functions vary continuously in $\alpha$ at every finite differentiation order, even though norms can be enormous. Linear ODE dependence gives the same continuity for the outputs. Under the antipodal map on the parameter sphere the scalar changes sign and the geometry and electromagnetic quantities do not. The initial data have this parity and the displayed equations preserve it at every differentiation order. Thus for $k\ge1$
$$
\alpha\longmapsto
(\Phi_{[1]}(1),\ldots,\Phi_{[k]}(1))
$$
is a continuous odd map $S^{2k}\to\mathbb C^k\simeq\mathbb R^{2k}$, and has a zero by Borsuk–Ulam. For $k=0$ there is no further condition.

At the final sphere $r=Q=1$, $r_V=0$, $r_U<0$, and both pure scalar jets vanish to order $k$. This is the horizon identification of [1, Lemma 4.2; 4, Proposition 2]. In particular the separate null reparameterizations normalize pure lapse jets and the residual linear rescaling sets $r_U=-1/2$. A gauge function depending on $U$ removes pure jets of the potential component, preserving the scalar zeros. The remaining pure derivatives of $r$ and $Q$ follow from the constraints, and the mixed ones from the equations. The mass terms do not change the identification at zero scalar jets. This matches characteristic data, not a claimed global evolution.

## Why this does not prove smooth gluing

The trace is smooth, but its choice depends on $k$ and only $k$ complex transverse conditions were set to zero. In fact the specific parameter choices here cannot give a compact sequence in $C^1$. For fixed $e,m$ the early field makes charge $Q_b>0.99$ in length $b\to0$ as $k\to\infty$. Since $\phi(0)=0$ and $r\le1$,
$$
Q_b\le e b^2\|\phi'\|_\infty^2/2 .
$$
Thus even the first derivative becomes unbounded in this gauge. This is a limitation of these profiles, not an obstruction for every choice of data.
