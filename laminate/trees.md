# Separating the two proposed families from an attainable value

Refer to [1, arXiv version](https://arxiv.org/pdf/2507.09398v1), Eqs. (2), (8), (9), Fig. 5. For the [specified data](statement.md), both Fig. 5 trees give $H\le63/250$. In fact for (a) we also check $H\le251611/10^6$; a one-step example in [verify.py](verify.py) has $H>0.251610230$. These are bounds on the specified families with their prescribed symmetrizations. We make no assertion about other trees of the same depth or about the accuracy of a particular numerical circle fit.

## Geometry and sign to certify

Denote by $X,Y$ the phases, with $X$ prescribed at fraction $r$. Use $(X,Y,r)=(a,b,2/5)$ for (a) and $(b,a,3/5)$ for (b), keeping the **same** complex coordinate $w$ throughout. For (b) relabel axes 1 and 2 as well, so both diagrams read as follows:

* Pair one: normal 2; pair two: normal 3.
* Join the pairs normal to 1, then join that mixture to pure $Y$ normal to 3.
* Symmetrize normal to 1.

For fixed $h$ write $m=(M+C)/2$, $c=i(C-M)$. If $z=N/D$ with $D\ne0$, the desired assertion is equivalent to
$$
\operatorname{Re}\big(((m+hc)D-N)\overline{cD}\big)\ge0 .
$$

## Fractions: [trees.py](trees.py)

The $X$ fractions in the two pairs are $u,v$ and the share of the second pair in the inner mixture is $d$. For (a), these are $v_4,v_3,v_2$ in Fig. 5. For (b) complement the two bottom fractions. Set $F=(1-d)u+dv$. Exactly the part of the unit cube satisfying $F\ge r$ is admissible: the share of the inner mixture must be $r/F$ and the remaining share is pure $Y$. This includes absent pairs and zero outer thickness.

Write $D_u=X+u(Y-X)$, $A_u=Y+u(X-Y)$ and likewise for $v$. Arithmetic and harmonic means give the two transverse entries before coating as $U/D_u,V/D_v$, where
$$
U=(1-d)XY+d A_v D_u,\qquad V=(1-d) A_u D_v+dXY.
$$
Hence
$$
2z=\frac{rU+(F-r)YD_u}{F D_u}+\frac{FYV}{T},\qquad
T=rYD_v+(F-r)V .
$$
In particular the coefficient of $YD_v$ is $r$, as follows by averaging **reciprocals**. All divisions on the admissible set are valid by positivity of imaginary parts as in [bounds.md](bounds.md). Set
$$
D_0=F D_u T,\qquad N=(rU+(F-r)YD_u)T+F^2YVD_u.
$$
Use $D=2D_0$ in the sign test (the code drops an overall positive factor 2). In order $(u,v,d)$, the polynomials $U,V,F$ are each multi-affine, $T$ has degrees at most $(2,2,2)$, and both $D,N$ have degrees at most $(4,3,3)$. Thus the test polynomial and $F-r$ have degrees at most $(8,6,6)$.

The script recovers their tensor Bernstein coefficients from the full rational grid $j/n$, $0\le j\le n$, on each axis with its indicated degree $n$. The collocation matrix used is $n^n$ times the ordinary Bernstein matrix, nonsingular by interpolation; common positive scale factors do not matter. Grid sampling here is of the **cleared polynomial**, even for $F=0$. No rational-function interpolation is used.

On each box accept if all sign coefficients are nonnegative; discard if all constraint coefficients are strictly negative. These tests suffice since the basis is nonnegative and sums to one. Otherwise use midpoint de Casteljau subdivision cycling through the axes. At averaging level $j$ the code has added rather than averaged $j$ times, so it multiplies that row by $2^{n-j}$, giving the same positive factor $2^n$ throughout. A negative sign at any admissible corner is an error, as is exhausting the depth budget. The leaf counts (accepted, discarded) for $h=0.252$ are $(58,1)$ and $(83,68)$, and for (a) at $0.251611$ they are $(127,1)$.

## Physical amounts: [amounts.py](amounts.py)

Independently work with total mass ten. Write $P=10r$, $Q=10-P$; let $(p,s)$ and $(l,n)$ be the two pairs of amounts of $(X,Y)$. Thus $p+l=P$ and $s+n+t=Q$ with $t$ the outer coat. All amounts are nonnegative. Put
$$
d=pY+sX,\quad e=lY+nX,\quad U=XY(p+s)^2+d(Xl+Y(n+t)),
$$
$$
V=(Xp+Ys)e+XY(l+n)^2,\quad W=(10-t)^2Ye+tV .
$$
Indeed $U/d$ is ten times the final second entry before symmetrization, while $V/e$ is the third entry of the inner mixture times its mass. The coated third entry is $10YV/W$. Thus
$$
z=\frac{UW+100YVd}{20dW}.
$$

For coverage choose the pair with the smaller $X$ amount (either at equality). Its two amounts divided by $P/2,Q$ respectively lie in the unit square. They can be written as $(x,xy)$ or $(xy,x)$ with $x,y$ in the unit interval. The other pair receives the rest of $X$ and an arbitrary fraction $q$ of the remaining $Y$. This gives four whole cubes without inequality constraints. At $x>0$ both pairs are present. Cancel a common factor $x$ by exact polynomial division before the sign test. At $x=0$ use continuity: the vanishing pair has bounded entries and its weighted contributions tend to zero.

Here the polynomial is built by symbolic multiplication in the monomial basis. To test its sign on a unit box substitute $r_j/(1+r_j)$ for each variable and multiply by $(1+r_j)^{n_j}$ in that variable, where $n_j$ is its degree bound. Nonnegative coefficients suffice on the positive orthant; the closed faces follow by continuity. Otherwise split the monomial polynomial directly by the substitutions $s/2,(1+s)/2$ on the chosen axis, clearing $2^{n_j}$. For $h=0.252$ the four cubes have $8,125,14,57$ leaves for (a) and one each for (b). At $0.251611$ the counts for (a) are $8,300,14,58$. No rejected or unexamined boxes are counted as certificates.
