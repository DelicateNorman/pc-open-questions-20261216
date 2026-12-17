# A reflected curvature, not a reflected Yang–Mills solution

Here and in [the estimate](cones.md) we give a proposed a priori argument for review. All constants are universal for the fixed geometry and group. The argument works on every compact time interval of an existing smooth solution. It does not construct the solution.

Use [the conventions of the question](statement.md), and put $G=(F+*F)/\sqrt2$. In time-space notation
$$
 F=dt\wedge E+*_3 B,\quad *F=dt\wedge B-*_3 E,\quad
 G=dt\wedge P+*_3 Q,\qquad (P,Q)=(E+B,B-E)/\sqrt2 .
$$
The norm on two-forms is the positive one (sum of squared independent components in an orthonormal frame). The rotation preserves it and commutes with covariant differentiation. The equations and Bianchi identity imply
$$
 d_A G=0,\qquad D^\mu G_{\mu\nu}=0.
$$
The wall condition is $P_n=0,\ Q_{\rm tan}=0$. In particular, the normal energy flux vanishes since it is, up to sign, the normal component of the color-contracted $P\times Q$.

Double the hemisphere to the unit round three-sphere. Arrange $A_n=0$ at the wall by a gauge transformation before reflecting. In signed normal distance $z$, for $A\mapsto u^{-1}Au+u^{-1}du$, use $u=\exp(-z\eta(z) A_z(t,0,\omega))$ with a cutoff equal to one near zero and supported in a collar. This need not preserve temporal gauge; all estimates below are covariant.

Extend $A,G$ by tensor pullback under spatial reflection. They are continuous and piecewise smooth, and $A$ is Lipschitz on compact slabs. In fact $G$ is $C^1$: in Gaussian coordinates its components with a normal index vanish on the wall, and the normal derivatives of the tangential components vanish by $d_A G=0$ and the gauge choice. The latter include components with a time index. This also gives matching traces of $DG$. The doubled connection has curvature $R$ with one-sided values
$$
 R=(G-\sigma *G)/\sqrt2,\qquad
 \sigma=+1\text{ on the original side},\quad -1\text{ on the other}.
$$
The star changes sign under reflection. This formula is almost everywhere; $R$ need not be continuous, and we never differentiate $R$. Throughout, the connection includes the Levi–Civita part on tensor indices. The metric $dt^2+g$ used for norms is parallel.

Both first-order equations for $G$ still hold. Commuting just once gives
$$
 D_t^2G-D^iD_iG+2G=H,\qquad
 H_{\mu\nu}=[R^\lambda{}_\mu,G_{\nu\lambda}]
             +[R^\lambda{}_\nu,G_{\lambda\mu}].
$$
Indeed apply $D^\lambda$ to the cyclic identity in $\lambda,\mu,\nu$, commuting the last two derivatives past the divergence. Spacetime indices are raised with $-dt^2+g$. The geometric term is the spatial Hodge curvature $k(3-k)=2$ on spatial degrees $k=1,2$ (unit sphere). The formula holds on the open halves and weakly on the double since $DG$ is continuous. No wall delta occurs in this wave equation.

For comparison, in flat space take a constant Abelian $G=dt\wedge dx$ at a wall $z=0$. Then $R$ contains a nonzero multiple of $\sigma\,dy\wedge dz$, so its divergence has a surface term. Extending the *connection* as a sourceless Yang–Mills solution is not justified even locally by the reflection rule.
