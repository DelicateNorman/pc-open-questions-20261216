# From a perpendicular shot to a saddle-center

Use the [question's normalization](statement.md). The result here is **local**; in particular a maximum along the whole connected family has not been proved.

## Half-return criterion

Start on the first symmetry section $y=0$, on the fixed Jacobi surface, with coordinates $(A,B)=(x,\dot x)$. Choose the prescribed sign of $\dot y$. Near a symmetric orbit follow the smooth flight to the second $y=0$ section near half a period later, not necessarily the next crossing. Write its map as $H$, with derivative at the orbit

$$
D H=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad
F(A,C)=H_2(A,0;C),\qquad c=F_A.
$$

Here $C$ is the Jacobi constant. The coordinates are canonical on the sections since the momenta are $(\dot x-y,\dot y+x)$; the fixed-energy flight preserves the restricted symplectic form (the extra flow direction from varying hit time pairs to zero on fixed-energy vectors). In particular $ad-bc=1$. Reversal acts by $R(q,p)=(q,-p)$ on both sections. Thus the full return is $D=R H^{-1}R H$, with local inverse on the specified flight. At a perpendicular shot its derivative and half-trace are
$$
D'=\begin{pmatrix}ad+bc&2bd\\2ac&ad+bc\end{pmatrix},
\qquad s=1+2bc.
$$

**Criterion.** If $F=F_A=0$, $b\ne0$, $F_C F_{AA}>0$, the point is an ordinary saddle-center at a strict local maximum of $C$. Indeed $C''=-F_{AA}/F_C<0$. At the fold $ad=1$ and $D'$ has nonzero shear. For $C$ slightly below, $F_A$ has opposite nonzero signs at the two solutions; $b$ keeps its sign. Thus one has $-1<s<1$, the other $s>1$.

This also tests the **unrestricted planar fixed-point equation**. Indeed $D z=z$ iff $H(Rz)=R H(z)$. The first component of the difference has nonzero $B$ derivative $-2b$ and vanishes at $B=0$, so eliminates exactly $B=0$. The second then gives $2F=0$. These equations differ from the ordinary return displacement by a smooth invertible multiplier near the zero (apply the integral difference formula to $H$ and the reversor). This proves the fold nondegeneracy, including the parameter unfolding, and excludes nearby extra fixed points.

Two intersections alone do not imply the criterion. For the symplectic maps
$H(A,B)=(A+b[B+F(A,C)],B+F(A,C))$, even with $b=1$ the choices $C+A^4$ and $C^3+A^2$ have the same local counts two, one, zero with increasing $C$ but lack a quadratic fold or a transverse unfolding, respectively. With $b=0$ and $F=C+A^2$, the return $(A,B+2F)$ has lines of fixed points. These are controls, not three-body counterexamples.

## Equal masses: use just a quarter

For $\mu=1/2$, spatial half-turn $I:(x,y,u,v)\mapsto(-x,-y,-u,-v)$ commutes with the flow, with $u=\dot x,v=\dot y$. Compose it with the usual time reversal to get the second reversor $(x,y,u,v)\mapsto(-x,y,u,-v)$. A shot from $(A,0,0,v_0)$, $A<-1/2,v_0<0$, to $(0,y,u,0)$ with $y<0,u>0$ in time $T$ therefore continues by reflection to its half-turn at $2T$, then returns at $4T$.

Now use $H$ for the **quarter** flight to $x=0$ with canonical coordinates $(y,v)$. The second reversor again acts by $R$. Thus $D=R H^{-1}R H$ is the half-flight identified back by $I$, and the full return is $D^2$. At a fold as above, $1+D'$ is invertible. Consequently $D^2 z-z$ differs from $D z-z$ by a smooth invertible matrix factor locally (integrate $D'$ along the segment from $z$ to $Dz$, then add the identity). The nondegeneracy survives, and the planar index is $2s^2-1$, still separating elliptic and hyperbolic on the two branches sufficiently near birth.

The vertical linearization decouples by reflection in the orbital plane. Along the orbit it is
$\ddot z=-(r_1^{-3}+r_2^{-3})z/2$. Let its quarter transfer matrix be $W$ in $(z,\dot z)$. Its determinant is one by constancy of the Wronskian. The same reversal calculation (both reversors preserve $z$ and reverse $\dot z$) gives
$$
s_v=2(1+2W_{12}W_{21})^2-1 .
$$
Changing hit time contributes no vertical term at a planar solution. The [enclosures](README.md) give $-0.954<s_v<-0.953$ at the fold. By continuity the elliptic branch sufficiently close to the fold is linearly stable in both nontrivial blocks. This says nothing about nonlinear stability.

## Persistence when the masses are slightly unequal

Return to a genuine half-flight from $y=0$ to $y=0$. At equal masses this map is $-D$ in section coordinates. Its upper right derivative is $-2bd\ne0$ at the fold. On $B=0$, the second component of $-D$ is a smooth multiple of the quarter residual $F$, with factor $-2a\ne0$ at the fold: subtract $H(A,0)$ from $R H(A,0)$, apply the integral difference formula to $H^{-1}$, then apply $-R$. Hence the half-flight residual $f$ also has $f=f_A=0$ and $f_C f_{AA}>0$. The Jacobian of $(f,f_A)$ in $(C,A)$ is nonsingular. Smooth dependence of the collision-free transverse flight on $\mu$ gives such a fold for every $\mu$ sufficiently close to $1/2$ from below. The itinerary and the strict vertical inequality persist. This proves a local birth with a fully linearly stable side for an interval of mass ratios, without an explicit interval width or a global continuation claim.
