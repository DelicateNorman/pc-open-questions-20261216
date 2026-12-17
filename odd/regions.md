# Rectangles with no lower requirement on odd viscosity

**Claim for review.** With the [problem's](statement.md) normalization, every coefficient, including zero, gives the global conclusion throughout each closed rectangle whose upper right corner is listed below. This uses the [weighted cubic estimate](cubic.md). The construction adapts [1, Lemma 19.9 and §§19.8–19.9] with the new coefficient, different faces and independent arithmetic. The sliding bounds we obtain need not be the $J$ values of [1].

| Initial radius $s$ | Force radius | Ratio $b$ of force radius to $s$ | Faces including terminal |
|---:|---:|---:|---:|
| 2.035 | 2.035 | 1 | 203 |
| 2.075 | 1.8675 | .90 | 178 |
| 2.115 | 1.692 | .80 | 154 |
| 2.155 | 1.5085 | .70 | 132 |
| 2.235 | 1.1175 | .50 | 90 |
| 2.333 | .58325 | .25 | 43 |
| 2.390 | .239 | .10 | 17 |
| 2.440 | .0002 | $1/12200$ | direct |

All entries are exact. The first seven strictly enlarge both coordinates of the respective rectangles in [1, Theorem 1.3]; the last includes the unforced ball of radius $97/40$ and extends it. No convex interpolation between rows is asserted.

## Energy tests

In normalized time write $v=sw$, $g$ for the normalized force **divided by $s$**, and $r$ for the signed odd-to-ordinary viscosity ratio. Then
$$
 w'+sB(w,w)=-Aw+r\partial_3\operatorname{curl}w+g,\qquad
 \|Aw(0)\|_0\le1,\quad\|Ag\|_0\le b.
$$
We use symmetric Fourier Galerkin cutoffs throughout this estimate. The odd operator is skew-adjoint and commutes with the scalar Fourier multipliers. The kinetic nonlinear term vanishes by incompressibility and periodicity. With the notation of [cubic.md](cubic.md),
$$
 X'/2=-J+\langle g,w\rangle\le-X+b\sqrt X,\qquad
 Y'/2\le-(1-s\kappa\sqrt Y)Z+\langle g,h(A)w\rangle .
$$

Initially $X\le Y\le1$ since $1\le h(j)\le j^2$. Thus $X\le1$ for all times by the scalar inequality (also at $b=1$). The last force term is at most $b\sqrt X$ since $h(j)/j\le1$. On the direct row $1-s\kappa=.000088>b$, so the face $Y=1$ points strictly inward by $Z\ge Y$.

## The seven graphs

In [faces.txt](faces.txt) a header gives $1000s,100b$. Start at $(E,B)=(1,1)$ in the $(X,Y)$ plane. Each positive first entry encodes $10^4m$, the slope parameter for
$$
 X=E-m(Y-B),\qquad B\le Y\le B+\Delta,\qquad \Delta=1/500.
$$
Advance to $(E-m\Delta,B+\Delta)$ after each ordinary line. A zero entry takes $m=0$ and is used only at $E=1$ with the kinetic bound. A first entry of $-1$ ends the row at the horizontal face $Y=B$, $0\le X\le E$. The allowed region has $X\le1$ below $Y=1$, $X$ at most the graph coordinate above it, and $Y$ at most the terminal height. All vertices, including the terminal one, have $E>0$.

For positive entries set $r_0=1$ and take $m$ as decoded. On the terminal face use $r_0=0,m=1$. Let $H$ be a positive lower bound for $1-s\kappa\sqrt Y$ on the face. If $\epsilon,c$ are the last two entries divided by $10^{10}$, both are positive. The normal derivative satisfies
$$
 (r_0 X'+mY')/2\le b^2/(4\epsilon)+\sum_{k\ne0} F(|k|^2)|\widehat w_k|^2,\qquad
 F(j)=\epsilon\left(\frac{r_0+m h(j)}j\right)^2-r_0 j-mHjh(j).
$$
Indeed the joined force functional is at most $b\|A^{-1}(r_0 I+mh(A))w\|_0$; use Young's inequality once for that norm.

## Spectral check and invariance

[faces.py](faces.py) verifies, using an upper square root at the top of the face for computing $H$,
$$
 M=\frac{cB-b^2/(4\epsilon)}{E}>0,\qquad
 F(j)+c h(j)<M\quad\text{for every integer }j\ge1 .
$$
It checks $1$ through $128$. Thereafter the squared force factor decreases weakly since $h(j)=.29j+.234$. The remaining part has forward difference
$$
 .29c-r_0-mH(.234+.29(2j+1)),
$$
which is nonpositive at 128 by the certificate and decreases. The arithmetic covers even shells with no lattice points.

Thus the normal derivative divided by two is **strictly** below $b^2/(4\epsilon)+MX-cY\le0$ since $X\le E$, $Y\ge B$, and $Y>0$ implies a nonzero shell. This proves the inward inequality on the entire face, not just its vertices. At a join both neighboring inequalities apply (or the kinetic constraint holds independently). A first exit is impossible: at a boundary contact each incident strict affine constraint decreases for a short positive time by differentiability. Even for a nonconvex corner, satisfying both suffices locally. Kinetic segments and $Y\le1$ require only the global kinetic bound wherever no sloped or terminal face is incident. This includes starts on the boundary.

[recheck.py](recheck.py) independently reconstructs $h$ from increments and checks both endpoints by clearing denominators and comparing with the true square root by integer squaring. At any endpoint $(x,y)$ with $x>0$ it checks $x(F(j)+ch(j))<cy-b^2/(4\epsilon)$ with the heat taken at the top of the entire face. At $x=0$ only the strict constant inequality is needed. Each test at fixed $j$ is affine along that face once $H$ is fixed. This method uses shells through 256 and the forward difference at 256. [search_faces.py](search_faces.py) only finds candidates; no floating search result is a premise.

## Continuation to the original equation

On each invariant region the terminal height $Y_*$ has $H_*=1-s\kappa\sqrt{Y_*}>0$. Thus $Y'/2+H_* Z\le b$, giving $\int_I Z\le(Y_*/2+b)/H_*$ on every interval of length at most one. This bounds $\|v\|_1$ uniformly and $\int_I\|v\|_2^2$ uniformly since $h(j)\ge.29j$.

For clarity, the continuation step of [1, Lemma 19.4] works as follows. Write $D=\|v\|_2^2$ and $S=\sum_{k\ne0}|k|^{-4}<\infty$. Then $\|B(v,v)\|_1\le2\sqrt{S}D$ by the convolution inequality: $|p+\ell|\,|\ell|\le(|p|^2+3|\ell|^2)/2$ and $\sum|\widehat v_k|\le\sqrt{S D}$. The $H^2$ energy test gives
$$
 D'+\|v\|_3^2\le 8 S D^2+2(sb)^2 .
$$
Use Gronwall with coefficient $8 S D$, starting at time zero for the first unit and at a point with $D$ no greater than its average on the preceding unit interval thereafter. This bounds $D$ for all times, uniformly in the cutoff, forcing, initial field and $r$. Integration gives the required sliding $H^3$ bound.

For fixed finite $r$, the equation now bounds the time derivative in $L^2_{\rm loc}H^1$ uniformly in the cutoff. On bounded time intervals compactness gives a subsequence converging strongly in $L^2 H^2$ (or use finite modes and the $H^3$ tail). The product bound in bilinear form permits passage to the limit and the $H^3,H^2,H^1$ energy triple gives $H^2$ continuity. Mode equations give the prescribed datum. The bounds pass by weak lower semicontinuity; the time-derivative bound need not be uniform in $r$.

Uniqueness follows by testing a difference in $L^2$: its nonlinear term is bounded after integration by parts by $\|v\|_\infty\|v-\tilde v\|_0\|v-\tilde v\|_1$ and $\|v\|_\infty\le\sqrt{S D}$. When the force vanishes, for any fixed $a\ge2$ the convolution estimate with $|p+\ell|^{a-1}|\ell|\le C_a(|p|^a+|\ell|^a)$ gives $\|B(v,v)\|_{a-1}\le C'_a\|v\|_2\|v\|_a$. The same energy argument propagates each initially finite $H^a$ norm on bounded time intervals and gives $L^2_{\rm loc} H^{a+1}$. Restarting at times of finite next norm before any positive time gives all orders there; the equation then gives smoothness.
