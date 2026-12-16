# A constraint from three frequencies

Use the [problem notation](statement.md). We prove a bound on the entire collection of transmissions, with **no identification of singular vectors across frequencies**. Our starting points are the signed pencil and the rapidity estimate of Akhmerov [1, Eqs. (28), (36), (114), (125)]. We also use the graph viewpoint discussed in [2] (see [context](README.md)).

## Graph versus off-diagonal matrix

Write $S=S(z)$ for the reduced scattering matrix and $J=P_L-P_R$. The function $S$ is analytic and contractive in the right half-plane: with $R=(zI+ih+LL^\dagger)^{-1}$ the defect $I-S^\dagger S$ is $4\operatorname{Re}(z)\,Q^\dagger L^\dagger R^\dagger R L Q$. This also proves invertibility of the defining pencil's resolvent via the positive definite Hermitian part of $R^{-1}$. Normalize the frequency step by taking $S(r)$ below to mean $S(\pi r/\beta)$.

Define $V=JSJ$, $A=(S-V)/2$. Then $A$ itself is analytic and contractive. Fix a positive real frequency. Let $s_i$ be the descending singular values of $A$. Use all generalized eigenvalues $\mu_i$ of
$$
(J+S^\dagger J S)w=\mu(I+S^\dagger S)w
$$
and order $T_i=1-\mu_i^2$ decreasingly. This list counts both members of each nontrivial pair, and includes zeros. The factor two cancels in all ratios.

The $\sqrt{T_i}$ are exactly the singular values of
$$
K=(I+SS^\dagger)^{-1/2}(V-S)(I+V^\dagger V)^{-1/2}.
$$
Indeed the graph isometry $W_S=\binom I S (I+S^\dagger S)^{-1/2}$ compresses $\operatorname{diag}(J,J)$ to the Hermitian normalized pencil. Here the binomial notation means vertical stacking. The image of $W_S$ under this involution is the graph of $V$, with isometry $W_V J$. Its coordinates in the graph of $S$ thus have singular values $|\mu_i|$, and those in the orthogonal complement have singular values $\sqrt{1-\mu_i^2}$ by Pythagoras applied to the two Gram matrices. The latter coordinates are $KJ$, using the row isometry $(I+SS^\dagger)^{-1/2}[-S,\ I]$.

We claim
$$
s_i\le\sqrt{T_i}\le\frac{2s_i}{1+s_i^2}.
$$
The first inequality follows by recovering $2A$ from $K$ with left and right factors of norm at most $\sqrt 2$. For the second, restrict $x$ to the span of right singular vectors of $A$ from index $i$ onwards. For unit $x$ there and any unit $y$ put $t=|y^\dagger Ax|\le s_i$. Then
$$
\frac{2|y^\dagger Ax|}{\sqrt{1+\|S^\dagger y\|^2}\sqrt{1+\|Vx\|^2}}
\le \frac{2t}{1+t^2}\le \frac{2s_i}{1+s_i^2}.
$$
Indeed the two norms are at most 1 and sum to at least $2t$, and $\log(1+u^2)$ is increasing and convex on $[0,1]$. In the min-max formula for $K$, take the input subspace $(I+V^\dagger V)^{1/2}$ times the chosen subspace; vary the output test vector as $(I+SS^\dagger)^{1/2}y$. This gives precisely the quotient displayed above.

Consequently, with $q_i=\operatorname{artanh}\sqrt{T_i}$,
$$
\tanh(q_i/2)\le s_i\le\sqrt{T_i}.
$$
These rapidities are finite. For example a zero pencil eigenvalue would give $S^\dagger JSx=-Jx$ for some unit vector $x$, forcing $S^\dagger Sx=x$ by contractivity. The defect formula then gives $LQx=0$ and $Sx=Qx$. Taking norms in $S^\dagger JQx=-Jx$ also gives $SJx=-JQx$. Hence $SJx=QJx$ by the same defect argument, impossible since $Q$ commutes with $J$.

## A Blaschke product and a clipped square

For odd integers $1<i<j$ put
$$
v=(i-1)/(i+1),\quad w=(j-1)/(j+1),\quad b=vw,\quad
\rho=(w-v)/(1-vw),\quad p=w(1-v^2)/\rho,\quad d=v(1-w^2)/\rho .
$$
Then
$$
\|A(1)-pA(i)+dA(j)\|\le b.
$$
Here $i,j$ denote **real** frequency indices. In the disk, integrate
$$
A((1+z)/(1-z))\big/\big[z B(z)\big],\qquad
B(z)=\frac{(v-z)(w-z)}{(1-vz)(1-wz)}
$$
on circles of radius tending to 1, dividing the contour integral by $2\pi\mathrm{i}$. The norm of the result is at most the reciprocal of the minimum of $|B|$ on the circle, tending to one. The three residues multiplied by $b$ give exactly the claimed combination. This step needs simultaneous analyticity and contractivity, not just a bound on each channel's rate of change.

For weights $k,l>0$, cap $M>0$, set $\lambda=(p^2/k+d^2/l)^{-1}$. We obtain the trace inequality
$$
\sum_n \min\{M,\lambda(\tanh(q_n(1)/2)-b)_+^2\}
\le\sum_n \big[\min\{M,kT_n(i)\}+\min\{M,lT_n(j)\}\big].
$$
To see it, split $A(i)$ and $A(j)$ by SVD, removing the singular directions where $ks_n(i)^2\ge M$ or $ls_n(j)^2\ge M$, respectively. Call the remaining matrices $U,W$, and let $r$ be the **sum** of the two removed ranks. Then $A(1)$ is a sum of a norm-$\le b$ matrix, a rank-$\le r$ matrix and $pU-dW$. By singular-value min-max (or best rank approximation),
$$
(s_{r+n}(1)-b)_+\le s_n(pU-dW).
$$
Charge at most $rM$ for the first $r$ terms. The remaining cost is at most
$\lambda\|pU-dW\|_F^2\le k\|U\|_F^2+l\|W\|_F^2$ by weighted Cauchy–Schwarz. This proves the result using the graph bounds, also when $r$ exceeds the matrix size.
