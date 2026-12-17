# Which laws saturate the quadrilateral bound?

Here is an independent calculation of the first transition of Aznagulov [1, Theorem 8.3, Appendix E], with an additional description of **all** saturating weak limits. No hinge construction is needed for this part. The post-transition capacity itself is not computed here.

Write $r=\rho$ and take the convex hull of $(-3,-2),(2,-2),(4,2),(-1,3)$ in that order. Put
$$
 (s,t)^T=(1,1)^T+B(u,v)^T,\qquad
 B=\begin{pmatrix}5/11&-2/11\\-1/3&1/6\end{pmatrix}.
$$
Both coordinates are nonnegative there. The two faces with $st=0$ are the axis intervals
$$
 I=[25/11,27/11],\qquad J=[5/3,11/6].
$$
Expanding gives the moment certificate from [1]:
$$
 (11/2)(1-st)=5u^2/6+v^2/6-3uv/4-2u/3+v/12.
$$
Consequently the smaller second moment cannot exceed $11/2$. Equality for a weak limit forces both variances to equal $11/2$ and support on these two segments.

**Claim for review.** The saturating weak limits are exactly all probability measures on these segments satisfying
$$
 \mathbb E s=\mathbb E t=1,\qquad
 \mathbb E s^2=51/22,\quad \mathbb E t^2=127/72,\qquad
 t\ge t_0=\frac{104r-115}{60(r-1)}\quad\text{on the second segment}.
$$
This class is nonempty precisely for $1<r\le455/118$. At its upper endpoint the law is unique. Below that endpoint the class includes laws diffuse along both segments. Every finite member is itself realizable.

## Necessity and existence of moment laws

The moment equalities follow by the affine change of variables and conversely imply the original first and second moments, since $st=0$. In [pair notation](pairs.md),
$$
 B\Lambda B^{-1}=
 \begin{pmatrix}5-4r&60(1-r)/11\\11(r-1)/3&5r-4\end{pmatrix},\quad
 g(s)=\frac{26r-23-11(r-1)s}{3},\quad
 h(t)=\frac{60(r-1)t-104r+115}{11}.
$$
The bound on $t$ follows from $h\ge0$. For $1<r\le455/118<4$ the first factor $g$ is positive on $I$.

A measure of mass $p$ on $[a,b]\subset(0,\infty)$ with first moment one and second moment $V\in(a,b)$ exists exactly for
$$
 1/V\le p\le(a+b-V)/(ab).
$$
The lower bound is Cauchy–Schwarz and the upper follows by integrating $(x-a)(b-x)\ge0$. Both are attained, by the single atom at $V$ and by the endpoint law respectively, so mix them. The upper equality forces endpoint support.

The upper bounds for the masses on $I,J$ before trimming are $583/1350,25/44$. Their sum exceeds one by $1/29700$; the lower bounds $22/51,72/127$ sum to less than one. The second interval is trimmed for $r>15/4$, and $t_0$ increases toward $26/15<127/72$. With $a=t_0,b=11/6,V=127/72$ the total upper excess becomes
$$
 583/1350+(a+b-V)/(ab)-1=(455-118r)/[1350(104r-115)] .
$$
This proves impossibility above the transition even for weak limits, and gives a unique endpoint law at the transition. Compactness therefore gives a strict capacity gap above it.

Below the transition choose masses strictly inside their intervals with sum one. For each, the required conditional mean $1/p$ is interior and conditional variance $V/p-1/p^2$ lies strictly between zero and $(b-1/p)(1/p-a)$. A beta density rescaled to $[a,b]$ realizes these moments: use relative mean $z=(1/p-a)/(b-a)$ and parameters $\kappa z,\kappa(1-z)$ where $\kappa$ is the maximum variance just given divided by the desired variance, minus one.

## Sufficiency

For finite laws satisfying the displayed conditions the two quantile margins have equal mass by torque balance. On the positive-margin parts form the increasing pairing of [pairs.md](pairs.md). The two residuals per unit parameter are nondecreasing, because $A(s)/(s g(s))$ and $D(t)/(t h(t))$ are increasing, while $-1/s$ and $-1/t$ are also increasing.

Here are explicit derivative checks. Multiply the first and second derivatives (one for each function) by the respective positive squares $(s g(s))^2,(t h(t))^2$. The resulting two quadratic polynomials have the following values at the endpoints of the **untrimmed** intervals, multiplied by 33:
$$
 \begin{array}{c|cc}
 &\text{left}&\text{right}\\
 I&-4r^2+57r-20&-4r^2+117r-80\\
 J&-4r^2+82r-45&-9r^2+47r-5 .
 \end{array}
$$
All are positive on $[1,4]$ by concavity and endpoint substitution. The second derivative of the $J$ polynomial before scaling is $-120(r-1)(5r-4)/11\le0$. The $I$ polynomial has second derivative $-22(r-1)(4r-5)/3$; when convex its derivative at the left endpoint is $4(r-1)(2r+5)/3\ge0$.

The only possible unpaired atom is at $t_0$ on the second segment. Its required longitudinal load per unit mass is $-11r/[60(r-1)]<0$, and it is initial there. On either segment we thus start at a nonpositive cumulative load and finish at zero by centring. Since the subsequent increments are nondecreasing, the cumulative graph is convex and stays nonpositive. The adjacent conductances of [two.md](two.md) complete the realization.

For a general law, partition each segment into intervals of length at most $1/N$. Replace the mass on the closure of each occupied bin (assign ties to just one bin) by at most three atoms in that closure matching its mass and first two moments, by Carathéodory. Use only the allowed intervals. The finite laws constructed in this way converge weakly to the given law by uniform continuity, and each is feasible by the finite argument. This proves the description.
