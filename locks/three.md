# A rational test that covers every three-group candidate

The negative Jacobian convention is used throughout. By [the geometric restrictions](geometry.md) the only case left for three distinct states is that of three distinct collinear heights. In increasing order let the positive height gaps be $d,f$, the phase gaps $x,y$, and the group sizes $a,b,c$.

## Force balance

Multiplying the imaginary force at each group by its size gives
$$
 ab\cos x\sinh d=bc\cos y\sinh f=-ac\cos(x+y)\sinh(d+f)=r.
$$
Zero is impossible since the three cosines cannot vanish together. The transverse quadratic form on group values $\xi_i$, divided by $r$, is
$$
 \frac{(\xi_2-\xi_1)^2}{d}+\frac{(\xi_3-\xi_2)^2}{f}
 -\frac{(\xi_3-\xi_1)^2}{d+f}.
$$
It is positive semidefinite of rank one by Cauchy–Schwarz, with exactly the two required zero directions. Thus $r>0$ is necessary. Choosing representatives of $x,y$ between $-\pi/2$ and $\pi/2$, both must have the same strict sign because $\cos(x+y)<0$. Negating all phases and frequencies if needed, take $x,y>0$.

Put
$$
 P=\tan x,\quad Q=\tan y,\quad e=PQ-1>0,\qquad H=-\tan(x+y)=(P+Q)/e.
$$
Let $u=\coth d,\ v=\coth f,\ z=\coth(d+f),\ T=u+v$. By force balance and hyperbolic addition,
$$
 T=\frac{\sinh(d+f)}{\sinh d\sinh f}=\frac{b^2}{r e},\qquad
 U=\frac{u^2-1}{T^2}=\frac{(ea/b)^2}{1+P^2},\qquad
 V=\frac{v^2-1}{T^2}=\frac{(ec/b)^2}{1+Q^2}.
$$
Equivalently $(u-z)/T=U$, $(v-z)/T=V$. Hence, with $W=1-U-V$ and $G=W^2-4UV$,
$$
 u/T=(1+U-V)/2,\quad v/T=(1-U+V)/2,\quad z/T=W/2,\quad G=4/T^2.
$$
Thus $W,G>0$. Conversely for $P,Q>0$, $e,W,G>0$, set $T=2/\sqrt G$ and define $u,v$ by these ratios. They are positive and satisfy $u^2=1+UT^2,\ v^2=1+VT^2$, so unique $d,f>0$ exist. Taking $r=b^2/(Te)$ gives the required equalities for $d,f$ and also for $d+f$ by the same addition formula. With phases $0,x,x+y$ and heights $0,d,d+f$, choose the frequencies in order as
$$
 \frac{r}{a}(-Pu-Hz),\qquad \frac{r}{b}(Pu-Qv),\qquad
 \frac{r}{c}(Qv+Hz).
$$
They cancel the real forces and sum to zero with multiplicities. They are rational when $P,Q$ are rational.

## Collective modes

Divide the complex Laplacian by $r$. Its edge weights between groups 12, 23 and 13 are
$$
 l=(u-\mathrm iP)/(ab),\quad m=(v-\mathrm iQ)/(bc),\quad
 h=(-z-\mathrm iH)/(ac).
$$
On group-constant vectors the off-diagonal entries are minus these weights times the target size, with diagonals chosen to make the row sums zero. The two roots after removing translation have sum $(a+b)l+(b+c)m+(a+c)h$ and product $N(alh+blm+cmh)$ by the principal minors, $N=a+b+c$. Write
$$
 L=U/a+1/b+V/c,\quad I=(P+H)/a+(P+Q)/b+(Q+H)/c,
$$
$$
 C=N/(abc),\quad D=1+PQ+H(P+Q),\quad M=H+UQ+VP .
$$
Using $uv-z(u+v)=-1$, their polynomial is
$$
 \chi(X)=X^2-(TL-\mathrm i I)X-C(D+\mathrm i TM).
$$
Its value at $-\mathrm iY$ with $Y=CM/L$ is real:
$$
 J=Y(I-Y)-CD.
$$
**Both roots have positive real part exactly when $J>0$.** Indeed translate that evaluation point to zero. The roots become $A+\mathrm i B$ and $E+\mathrm i F$, with $A+E=TL>0$, $AF+BE=0$. If either real part is zero the product is zero. Otherwise $J=AE(1+B^2/A^2)$. This avoids selecting branches of a complex square root.

## Splitting groups

On within-group zero-sum vectors the real parts of the original complex Laplacian eigenvalues are, respectively,
$$
 a+(r/a)(u-z),\quad b+(r/b)(u+v),\quad c+(r/c)(v-z).
$$
Both transverse blocks give the same formulas with $u,v,z$ replaced by $1/d,1/f,1/(d+f)$. All are strictly positive. Thus no test is lost by the reduction. Translation in the complex plane splits off by the weighted mean, and the transverse operators are symmetric on sites. All symmetry zeros are semisimple.

For $a,b,c=1,1,5$ and $P=1/5,\ Q=8$, one gets $G=1249/16900$ and $J=32716264/35885205$. The frequencies are $-7103/1170,-1321/260,5219/2340$ in group order. This proves the seven-site upper bound. The [finite sign decomposition](elimination.md) excludes all smaller populations with three groups.

## Perturbing the frequencies

The seven-site construction persists for an open neighborhood in the sum-zero frequency hyperplane, including choices with pairwise distinct frequencies. Fix the complex plane of the example, choose local angle lifts and impose zero complex mean by a translation. The complex vector field maps this slice to the zero-mean space by antisymmetry. On that space its derivative is invertible by the collective and splitting tests, so the implicit function theorem gives nearby equilibria for all sufficiently small centered frequency changes. They remain non-real and the in-plane spectral inequalities persist by continuity. Each transverse symmetric matrix still kills the constant vector and the new height vector, which remain independent, and its remaining eigenvalues stay strictly positive. Thus this perturbation also preserves the full quotient test. It need not preserve the three groups.
