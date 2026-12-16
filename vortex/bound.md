# A strict upper bound for every degree at least 64

**Claim for review.** With the conventions of the [question](statement.md), the full real Morse index $I_n$ is strictly less than $n(n-1)$ for every integer $n\ge64$. This leaves a finite range in the conjecture. We also give an independent [large-degree limit](limit.md).

## 1. Common coordinates and decomposition

Use the standard positive profile $f=f_n$ of [del Pino et al., §1](https://arxiv.org/pdf/2608.04976v1). Write
$$
x=r/n,\quad s=\log x,\quad y=x^2-1,\quad g(s)=f(ne^s),\qquad
g''+n^2(y-x^2g^2)g=0.
$$
Primes here denote $s$ derivatives. The radial energy has kinetic term $\int |u'|^2 ds$. We count negative **directions**, so the positive weight in the spectral norm need not be incorporated into the potential. It suffices to work with compactly supported smooth functions away from zero with finitely many angular harmonics. Indeed a point has zero $H^1$ capacity in the plane (a logarithmic cutoff from radius $\epsilon^2$ to $\epsilon$ costs $2\pi/|\log\epsilon|$ in gradient energy), and angular truncations converge in $H^1$ for these test functions. The potential in the original coordinates is bounded. Approximating a basis preserves strict negativity on any given finite-dimensional negative subspace.

For $m\ge1$ set $t=m/n$. The harmonics $n-m,n+m$ give two real copies, with coefficients $(a,b)$ or $(ia,-ib)$ respectively, $a,b$ real. Substitution and integration over angle give, up to $2\pi$, the form
$$
\int \left(|u'|^2+n^2 u^\top B u\right) ds,\qquad
 B=\operatorname{diag}((1-t)^2,(1+t)^2)-x^2 I+x^2 g^2
 \begin{pmatrix}2&1\\1&2\end{pmatrix},\quad u=(a,b)^\top .
$$
This is (2.1) in the cited paper. In variables $U=(a+b)/\sqrt2,\ V=(a-b)/\sqrt2$ it has diagonal $t^2-y+3x^2g^2,t^2-y+x^2g^2$ and off-diagonal $-2t$.

For any scalar component vanishing at the ends, integration by parts gives
$$
\int \left(|v'|^2+n^2(x^2g^2-y)v^2\right)ds
=\int g^2|(v/g)'|^2 ds.
$$
This removes the common scalar term. The remaining matrix is
$$
\begin{pmatrix} t^2+2x^2g^2&-2t\\-2t&t^2\end{pmatrix}.
$$
It is positive semidefinite for $t\ge2$. The unpaired $m=0$ sector has one radial and one phase component, with potentials $-y+3x^2g^2$ and $-y+x^2g^2$, so is also nonnegative. Only $1\le m<2n$ need to be retained. We do not need to exclude the translation sector separately.

## 2. A profile barrier

Suppose $0<b\le1/10$ and $n^2b^3\ge4$ (the letter $b$ now denotes the barrier parameter). We claim that
$$
g\ \ge\ w=\frac{\sqrt y}{x}\left(1-\frac{b^2}{y^2}\right)^2\qquad(y>b).
$$
To see this put $G=\sqrt y/x$, $q=b/y$, $L=(1-q^2)^2$. By differentiating, using $d/ds=2(1+y)d/dy$ and $G'/G=1/y$,
$$
\frac{qy^2}G [w''+n^2(y-x^2w^2)w]
=\left[n^2 b^3\sum_{j=0}^3(1-q^2)^j-2b-q\right]L
 +32q(b+q)^2(2q^2-1).
$$

For $q^2\ge1/2$ both terms are nonnegative. Otherwise replace $n^2b^3$ by 4 and $b$ by $1/10$ to obtain a lower polynomial $P(q)$. Its positivity on $[0,3/4]$ has a short rational check. For $[l,r]$ equal to $[0,1/2]$ or $[1/2,3/4]$, all coefficients of $(1+z)^{10}P((l+rz)/(1+z))$ are positive, the minimum in both lists being $18423/6400$. See [verify.py](verify.py) for the binomial expansion and [controls.py](controls.py) for a separate symbolic derivation and Sturm test.

Thus $w$ is a subsolution. The ratio $w/g$ starts at zero and tends to one at infinity. At an interior maximum above one, $w''\le (w/g)g''$ contradicts the residual inequality since $w>g>0$. This proves the claim. In particular with $c=2b$,
$$
x^2g^2\ge y-e,\qquad e=4b^2/y,\quad F=y-e\ge0 \qquad(y\ge c),
$$
by $(1-q^2)^4\ge1-4q^2$.

## 3. Bracketing on the three pieces

Drop continuity at cuts for upper bounds on the index. The restricted functions on each side retain their original regularity but may now have free traces. In particular, imposing a vanishing trace on **one** scalar component at an otherwise free endpoint costs at most one extra negative direction by codimension. The number of extra directions in all bounds below is stated before the factor two for angular copies.

**Core, $y\le c$.** Drop the positive matrix term proportional to $g^2$ in the original basis. An angular component $j=n\pm m$ with $j^2\ge n^2(1+c)$ is already nonnegative. For each other component charge one trace at the outer circle and use zero boundary values for the remaining estimate. Altogether the resulting Dirichlet contributions are at most twice the scalar disk count below 1 for radius $n\sqrt{1+c}$. Indeed the retained harmonics are distinct, and each has at most two real copies. By [Filonov, Levitin, Polterovich and Sher, Theorem 1.2](https://arxiv.org/pdf/2203.07696v4) this is at most $n^2(1+c)/2$ **including** the factor two. We use the Dirichlet theorem only. The disk count is in the unscaled physical radius.

**Middle, $c\le y\le2+c$.** Replace $x^2g^2$ by $F$ in $B$. This lowers the matrix. In the $U,V$ basis the result is
$$
B_*(y,t)=\begin{pmatrix}t^2+2y-3e &-2t\\-2t&t^2-e\end{pmatrix}.
$$
It increases in Loewner order with $y$, also beyond the middle region. On a subinterval with endpoints $y_0,y_1$, use its left endpoint matrix and let $h=\tfrac12\log((1+y_1)/(1+y_0))$. The negatives of the two eigenvalues at the left are
$$
z_\pm=e-F-t^2\ \pm\sqrt{F^2+4t^2}.
$$
For each $z>0$ the Neumann count is the number of integers $k\ge0$ with $(k\pi/h)^2<n^2z$, namely $\lceil nh\sqrt z/\pi\rceil$. A zero value costs nothing. No derivative of a varying eigenbasis enters: the comparison matrix is constant on each subinterval. If it is already nonnegative, the rest of the ray is free of negative directions even with a free endpoint.

**Exterior, $y\ge2+c$.** At most one direction is needed, even if the last frozen matrix is not nonnegative. Impose just $V=0$ at the cut. Use the scalar identity from §1 on $V$ alone and keep the full diagonal for $U$. After dropping both nonnegative derivative terms, a lower matrix is
$$
\begin{pmatrix}t^2+2y-3e&-2t\\ -2t&t^2\end{pmatrix}.
$$
Since $2y-3e\ge4+4b-12b^2/(2+2b)\ge4$, it is positive semidefinite. There is no boundary term from $U$ because we did not integrate its kinetic term by parts.

## 4. Finite certificates, $64\le n\le319$

Take $b=1/10$; $64^2 b^3>4$. For each $(n,m)$ the [integer generator](verify.py) proposes a partition, starting at $y=c$ and stopping at $2+c$ or a nonnegative left matrix. Its cost at a nonterminal step is at most two. It charges an upper count of positive $z$'s and chooses a length for which $nh\sqrt{z_+}\le\pi$ whenever $z_+>0$. At a terminal step it charges at least one if the matrix is not nonnegative, only allowed at $2+c$.

Here are details of the rounding. $S=10^9$, $Y=Sy$. Increase $e$ to $\lceil S^2/(25Y)\rceil/S$, which changes the comparison matrix downward. Bound $t^2$ from below in the common term and round the root outward in each branch, producing integer upper bounds $Z,W$ in units $1/S$. For $Z>0$ set
$$
T=\left\lfloor\frac{628 S^2}{100 n\lceil\sqrt{ZS}\rceil}\right\rfloor.
$$
Then $T/S\le 2\pi/(n\sqrt{Z/S})$. Multiply $1+y$ by a lower fifth-order Taylor approximation to $\exp(T/S)$ with every term rounded down to units $1/S$, round down again, and cap at $1+(2+c)$. This gives the next endpoint with the required length. Every step must make strict progress.

The [separate replay](replay.py) takes these endpoints and costs as untrusted input, checks the chain, rebuilds the matrix in the original basis using $e=1/(25y)$, and bounds its negative inertia from the determinant and trace. It independently checks positivity of $n^2 B_*+(\pi/h)^2 I$ by principal minors, using $\pi>3.1415$ and
$$
 h=\operatorname{atanh}d\le d+d^3/3+d^5/5+d^7/7+d^9/[9(1-d^2)],
 \qquad d=\frac{y_1-y_0}{2+y_0+y_1}.
$$
This is a geometric upper bound for the positive series tail. The replay neither needs the $Z,W$ enclosures nor trusts how the partition was chosen.

For each degree let $K_n$ be the sum of core trace charges and middle and exterior charges over $1\le m<2n$ for one copy. The two calculations check
$$
 I_n\le 3n^2/5+2K_n<n(n-1).
$$
Across 97,792 blocks with 1,359,614 finite intervals, the smallest gap between the last two quantities is $82/5$ at $n=64$ ($K_{64}=779$). For example $K_{65}=803$ and $K_{319}=13308$.

## 5. One estimate for every $n\ge320$

Use $b=1/28$, so $n^2 b^3\ge4$. Put $r_0=1/320$. We upper bound $I_n/n^2+1/n$, replacing $1/n$ by $r_0$ in each nonnegative summand. The disk, the extra $1/n$, the core traces and the exterior together cost at most
$$
(1+c)/2+r_0+2(2+c/2)r_0+4r_0.
$$
Indeed the $n-m$ component needs at most $2n$ traces, and $n+m$ at most $n(\sqrt{1+c}-1)\le nc/2$, per copy.

Use six equal $y$-intervals of length $1/3$, and 56 bins $(l,u]$ of width $1/28$ for $t\in(0,2]$. Each bin contains at most $n/28+1$ admissible integers $m$ under $t=m/n$. At each left radial endpoint use
$$
 z_+\le e-F-l^2+\sqrt{F^2+4u^2},\qquad
 z_-\le e-F-l^2-\sqrt{F^2+4l^2}.
$$
For each positive upper bound $z$ add
$$
 2(1/28+r_0)(r_0+h\sqrt{z}/\pi)
$$
using $\lceil v\rceil\le1+v$ for $v>0$. In [verify.py](verify.py) the upper bound for $h$ is $(v-v^2/2+v^3/3)/2$ with $v=1/[3(1+y)]$; the denominator $\pi$ is lowered to $3.14$. All square roots are rounded outward to units $1/S$. The resulting total is at most $0.986662<1$.

The check in [controls.py](controls.py) uses $b=1/29$, seven intervals, 64 bins and 224-bit balls with direct logarithms. Here $\sqrt{F^2+4t^2}-2t$ decreases, so for $z_+$ we may separately maximize that term at $l$ and $2t-t^2$ at the point closest to 1. The total is below $0.969$.

This finishes the claimed range. Neither the exact index in this range nor the dimension of the bounded kernel follows from these upper certificates.
