# The contraction certificate

Use [the star notation](star.md): $D$ is the current degree, $x=D\beta^2$, $t=12/7$. The target is a total weight at most $999/1000$ for $0\le x\le309/500$. All comparisons in [verify.py](verify.py) are rational.

## Small cases

The old total is bounded by $(e^{2x}-1)/2$ since $\cosh z\le e^{z^2/2}$. This suffices through $x=0.54$. Degree zero is immediate. In degree two, the old total is $(\cosh(4\beta)-1)/4$, bounded using $(4\beta)^2\le8\cdot309/500$. In degree one the old total is smaller than or equal to this degree-two endpoint bound: at the common endpoint in $x$, compare $\sinh^2\sqrt{x}$ with $\tfrac12\sinh^2\sqrt{2x}$ by the series for $\sinh z/z$.

## Remainder of the range

Use rectangles $r\le x\le s$ in $[0.54,0.618]$ and $l\le D\le h$ with $l\ge3$. Denote the lower bound on $1/D$ by $z=1/h$ or zero if the upper endpoint is infinite. The mass of the first level before applying $q_D$ is at most
$$
 D\sinh^2\beta\cosh^{2D-2}\beta\le
 x e^{x-2x/(3D)}\le\frac{s e^s}{1+2rz/3}.
$$
Indeed $\sinh b/b\le e^{b^2/6}$ by comparing the successive coefficient ratios in the series in $b^2$. For all odd levels $j\ge3$ before applying $t$, the total is at most
$$
 e^s(\sinh s-s)(1-z)(1-2z).
$$
For each such $j\le D$, use $\binom D j\beta^{2j}\le x^j(1-1/D)(1-2/D)/j!$ and the same exponential bounds on the remaining factors.

## A rational bound for the projection

The function $1/(t-k(v))$ decreases for nonnegative $v$. Thus $M_D$ is at most its value with $\beta^2=r/D$. Using the particular choice of $t$, partial fractions give this endpoint value as
$$
 \frac1t+\frac{3}{2t^2}\left(R_{1/2}-R_{5/2}\right),\qquad
 R_a=\mathbb E\frac1{a+(r/D)S_{D-2}^2}.
$$
Indeed $v^2+3v+3(1-1/t)=(v+1/2)(v+5/2)$.

For $m=D-2$ the exact finite fraction is
$$
 R_a=\frac1{a+\dfrac{b_1}{1+\dfrac{b_2}{a+\dfrac{b_3}{1+\cdots}}}},
 \qquad b_j=rj\max(0,1-(j+1)/D).
$$
To see this, represent multiplication by $S_m$ on functions symmetric in $m$ signs. Use the orthonormal basis of sums of all products of $j$ distinct signs divided by $\sqrt{\binom m j}$, $0\le j\le m$. Multiplication only changes the degree by one. Counting deletions and additions gives off-diagonal entries $\sqrt{j(m-j+1)}$ between $j-1$ and $j$. Call this matrix $A$. The constant vector in function space is the first basis vector. The first diagonal entry of $(\sqrt a I+i\sqrt{r/D}A)^{-1}$ is $\sqrt a R_a$ by sign symmetry. Successively eliminating the last coordinate gives denominators $\sqrt a+b_j/(\sqrt a+\cdots)$, with **plus** signs from $i^2=-1$. Rescale alternate levels to obtain the displayed fraction. The first zero numerator cuts it off.

A truncation retaining an even number of numerators bounds $R_a$ from above, an odd one from below: the omitted tail adds a nonnegative quantity to the last denominator, and each reciprocal reverses order. Each odd-indexed numerator decreases the result when increased; each even-indexed one increases it. For an upper bound insert $D=l$ on odd levels and $D=h$ on even levels, with $1/h=0$ for the infinite tail. Reverse for a lower bound. These componentwise estimates allow the endpoints to be mixed.

The [certificate](boxes.json) uses depth 32 for the upper bound on $R_{1/2}$, 31 for the lower bound on $R_{5/2}$. With the resulting upper bound $M$ on $M_D$, multiply the first-level bound by $\min(1,t-1/M)$ and the higher-level bound by $t$, and add. The largest certified upper bound is below $0.998972$. Each row has the form $[1000r,1000s,l,h]$ with an integer 0 encoding infinity only in the last position. Check every elementary thousandth interval in $x$ separately for full coverage in integer $D$.

For $0\le y\le3$ the checker bounds $e^y$ by its degree-20 Taylor polynomial plus twice the first omitted term. This also gives an upper bound on $\sinh y$ by replacing $e^y$ in $(e^y-1/e^y)/2$ by that upper bound. The small-degree $\cosh$ bound uses its terms through degree 24 plus twice the next one. In each case subsequent ratios are below $1/2$. The cover generator uses a floating-point subdivision heuristic, but only its list of integer endpoints enters the proof.
