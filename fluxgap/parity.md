# A binary congruence beyond exact parity

This note concerns alternating 3-forms over $\mathbb F_2$. A singular line is a two-dimensional vector subspace $\langle x,y\rangle$ with $\tau(x,y,-)=0$. For a vector $x$, write $B_x=\tau(x,-,-)$, $R_x=\ker B_x$. All vector-space dimensions here are over $\mathbb F_2$.

**Claim for review.** For even $n\ge8$, the number of nonzero $x$ in $V$ with $\dim R_x\ge4$ is **odd**, even if $\tau$ is degenerate. In fact an odd number of them lie in every hyperplane. Thus a singular line spread (all nonzero radicals of dimension two) cannot occur. This is about exact equality, not an asymptotic separation.

## Odd-dimensional Pfaffians

For an alternating 3-form $\sigma$ on a space of odd dimension $m\ge5$, consider the alternating matrix $M_x=\sigma(x,-,-)$. The vector of principal Pfaffians deleting one row and column equals $x f(x)$ for a homogeneous polynomial $f$ of degree $d=(m-3)/2$, possibly zero.

Indeed take formal indeterminates for $x$. Both $x$ and the Pfaffian vector are in the kernel: for the latter, expand the Pfaffian after adjoining a duplicate row and column. If all these Pfaffians vanish take $f=0$; otherwise the matrix has rank $m-1$ over the rational function field. Proportionality there implies polynomial divisibility by each corresponding $x_i$, by coprimality of distinct indeterminates. For nonzero specializations $f(x)=1$ exactly when the radical has dimension one. The principal minor criterion follows by reducing an alternating form to symplectic pairs plus kernel, or selecting coordinate vectors giving a basis modulo its radical.

Consequently the number of vectors with one-dimensional radical is even: $f(0)=0$ and the sum over $\mathbb F_2^m$ of any polynomial of total degree below $m$ is zero in the field, by summation of each monomial over a missing coordinate.

Use the volume identification to view the complementary principal Pfaffians deleting **three** indices as a trivector $P(x)$. Its degree is $d$. It vanishes when $\dim\ker M_x>3$ and equals $x\wedge y\wedge z$ when $(x,y,z)$ is a basis of the three-dimensional kernel. Indeed the alternating $(m-3)$-form obtained by summing products over pairings of $M_x$ has these Pfaffians as coordinates. At rank $m-3$ it descends to a volume form on the quotient by the kernel, as evaluation on a symplectic basis shows. There is no choice of nonzero scalar over the binary field.

## Vanishing of a polarization

Now $H$ has odd dimension $m\ge7$, and $\sigma$ is any alternating 3-form on $H$. For an alternating 2-form $\eta$ define
$$
 Y(\eta)=\#\{x\ne0:\dim\ker M_x=3,\ \eta(x,\ker M_x)\ne0\}\pmod 2.
$$
This is linear in $\eta$. To prove additivity take a relevant $x$ and a basis $(x,y,z)$ of its radical. In binary coordinates $a=\eta(x,y)$, $b=\eta(x,z)$, the summand is $a+b+ab$. Its polarization with another 2-form $\theta$ is
$$
 \eta(x,y)\theta(x,z)+\eta(x,z)\theta(x,y)
 =\langle\theta,\iota_{\eta(x,-)} P(x)\rangle .
$$
Here $\iota$ is contraction by a covector. Multiplying the right side by $1+f(x)$ removes the unwanted terms with radical dimension one, and larger radicals have $P(x)=0$. Thus summing the polarization amounts to summing a polynomial over all $x$ of degree at most $2d+1=m-2<m$. This gives zero. Since $Y(0)=0$, linearity follows.

## Decomposable tests via character sums

It suffices to prove $Y(\eta)=0$ for $\eta=\alpha\wedge\beta$ with independent covectors. Write $U=\ker\alpha\cap\ker\beta$, of odd dimension $m-2\ge5$. Let $Z$ count singular lines of $\sigma$ on which $\eta$ is nonzero. Each such line has a unique ordered basis $(a+u,b+v)$ projecting to the two standard basis vectors under $(\alpha,\beta)$, with fixed lifts $a,b$ and $u,v\in U$. Singularity can be tested just against $U$ since that line complements $U$. Hence by character orthogonality
$$
 Z=2^{-\dim U}\sum_{t\in U}\sum_{u,v\in U}
 (-1)^{\sigma(a+u,b+v,t)} .
$$
For fixed $t$, summing over $v$ leaves a sum of signs over the affine solution set in $u$ of $\sigma(a+u,U,t)=0$. Its translation space, when nonempty, is the radical of the contraction at $t$ **within $U$**, say of dimension $k_t$. Thus the contribution after normalization is zero or $\pm 2^{k_t}$. If $k_t=1$, then $t\ne0$ and the radical is $\langle t\rangle$. The right side of the linear system annihilates $t$, so it belongs to the image; the remaining sign is constant along $t$ by alternation. The contribution is then $\pm2$. All other contributions vanish modulo 4. By the odd-dimensional Pfaffian argument applied to $\sigma|_U$, there are evenly many $t$ with $k_t=1$. Therefore $4\mid Z$.

Count incidences of these lines with their three nonzero vectors. For each nonzero $x$ with $\eta(x,\ker M_x)\ne0$ the number of such lines through $x$ is $2^{\dim\ker M_x-2}$: exactly half the radical pairs nontrivially with $x$, and adding $x$ gives the same line. All other vectors contribute zero. Consequently $3Z/2\equiv Y(\eta)\pmod 2$. This proves $Y=0$ on generators, hence everywhere. The requirement $m-2\ge5$ matters: in dimension three the scalar $f$ can be constant one.

## Extension by one dimension

Take any hyperplane $H<V$ with $\dim V=n$ even and $n\ge8$, put $\sigma=\tau|_H$ and $\eta=\tau(e,-,-)|_H$ for $e$ outside $H$. For a nonzero $x\in H$, adjoining the extra row and column increases the rank of $M_x$ by two if $\eta(x,-)$ is nonzero on $\ker M_x$, and otherwise preserves rank by simultaneous row and column operations. A one-dimensional radical is necessarily $\langle x\rangle$ and therefore cannot pair nontrivially. It follows that among nonzero vectors in $H$ the number with $\dim R_x\ge4$ is the number with $\dim\ker M_x\ge3$ minus the integer count defining $Y$. The former is odd by the first argument, and the latter even. Finally there are $2^n-1$ hyperplanes, each nonzero vector counted in $2^{n-1}-1$ of them, proving the ambient parity too.
