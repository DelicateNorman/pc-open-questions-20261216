# Transport of a marked leaf and the count of open paths

Use the [product](product.md) and [local](local.md) estimates. Here $w_j$ **includes zero**; in (4) and (7) we still use only its positive indices. As in Derrida–Shi §§7–8, the path from an initial leaf to the root is open if the two inputs at each merge on it sum to at least one, including equality. Write $N_j$ for the number of open leaves in a depth-$j$ tree ($N_0=1$). It can be positive even when $X_j=0$.

We show for every fixed integer $r\ge1$ that
$$
 \mathbb E N_n^r\asymp P_n^r/(n+1)^2.                             \tag{11}
$$
Thus for $b<2$ the order is $n^{rb-2}$, as anticipated in (40)–(41) of Derrida–Shi (reading their prediction as two-sided order bounds). For $b=2$ this includes a factor $(\log n)^{-r}$ relative to the pure power. The proof uses the killed walk from §2.2 of Hexagon 2612.02330v2 and adapts the marked-leaf and factorial recursions in the [H40–H41 notes](https://github.com/jackelinemontalvo221-cyber/derrida-retaux-criticality/tree/78276a4f774d9b5bccebddac46a4ede821e31cb3), whose assumptions of finite tilted third moment exclude our laws.

## Linear propagation

On nonnegative indices let
$$
 T_j h(k)=\frac{(h*w_j)(k+1)}{g_j},\quad
 M(h)=\sum_{k\ge0}(k+1)h(k),\qquad V(h)=\sum_{k\ge0}h(k).
$$
For $h\ge0$, $T_j$ transports a measure by a walk at $k+1$ with step $J_j-1$, where $J_j$ has law $w_j/g_j$ and is independent of the past. The walk is killed upon reaching zero. Since $\mathbb E J_j=1$, $M$ is preserved and $V$ is nonincreasing. From $s=\lfloor n/2\rfloor$ to $n$, a walk started at $k+1\le n-s$ survives only if one of its first $k+1$ jumps has $J_j>0$. As $\Pr(J_j>0)\le C/(n+1)$ on this block, including also larger starting heights by the trivial bound yields
$$
 V(T_{n-1}\cdots T_s h)\le C M(h)/(n+1).                            \tag{12}
$$

Suppose $h_{j+1}=T_jh_j$ and $0\le h_0(k)\le C(1+k)^{-2-a}$ with $a=b/2$. Then $V(h_j)\le C/(j+1)$ and
$$
 h_j(k)\le C\frac{(j+1)^a}{(j+1+k)^{2+a}}.                        \tag{13}
$$
We give a bound that also handles sources. Suppose $h_{j+1}\le T_j h_j+S_j$ with the same initial bound and
$$
 V(h_j)\le C/(j+1),\qquad S_j(k)\le C\frac{(j+1)^{a-1}}{(j+2+k)^{2+a}} .
$$
Put $d=j+2+k$ and induct on $j$ with target (13) and constant $B$. In the convolution split the jump index $i$ at $d/2$. For $i\le d/2$, use the inductive bound at $k+1-i$ and $(1-i/d)^{-2-a}\le1+C_0i/d$. For $i>d/2$ use (7) on $w_j(i)$ and the mass bound on $h_j$. This gives
$$
 h_{j+1}(k)\le\frac{(j+1)^a}{d^{2+a}}
  \left[B(1+C_0/d)+C_1/(j+1)\right].
$$
Since $(1+1/(j+1))^a\ge1+c_a/(j+1)$ for $c_a=2^a-1>0$, this closes for $d\ge D(j+1)$ with $D$ sufficiently large and $B\ge2C_1/c_a$.

For $n=j+1,\ d=n+1+k<Dn$, (7) and the mass bound give $h_{i+1}(l)\le h_i(l+1)+C/(i+1)^3$ at every index. Iterate from $s=\lfloor n/2\rfloor$:
$$
 h_n(k)\le h_s(k+n-s)+C/(n+1)^2.
$$
The first term consumes at most $(2/3)^a$ of the inductive budget at $n$ (the denominator $d$ is unchanged), and the rest fits after increasing $B$. This proves (13).

## Factorial moments

For $r\ge1$ use $U_{r,j}(k)=2^k\mathbb E[\binom{N_j}r\,;\,X_j=k]$, $h_{r,j}=U_{r,j}/P_j^r$. Since $N_{j+1}=(N_j^{(1)}+N_j^{(2)}){\bf1}_{X_j^{(1)}+X_j^{(2)}\ge1}$, the binomial identity gives
$$
 h_{r,j+1}=g_j^{1-r}T_jh_{r,j}+S_{r,j},\quad
 S_{r,j}(k)=\frac1{2g_j^r}\sum_{i=1}^{r-1}(h_{i,j}*h_{r-i,j})(k+1).
$$
The initial array is $w_0$ for $r=1$ and zero otherwise. We prove $M(h_{r,j})=O_r(1)$, $V(h_{r,j})=O_r((j+1)^{-1})$ and (13) by induction on $r$. The first order is the linear case. From the lower orders,
$$
 M(S_{r,j})\le C_r/(j+1),\quad V(S_{r,j})\le C_r/(j+1)^2,\qquad
 S_{r,j}(k)\le C_r(j+1)^{a-1}/(j+2+k)^{2+a}.
$$
For the first inequality distribute the first power over the two factors; for the last use the pointwise bound on the larger input index and total mass on the other.

For $r\ge2$, (1) gives $g_j^{1-r}\le1-c_r/(j+1)$ for some $c_r>0$. The recursion for $M$ thus keeps it bounded (compare with a constant). Applying (12) from half time and summing the remaining source masses gives the claimed bound for $V$. The sourced version of (13) now applies since $g_j^{1-r}\le1$. Summing against $2^{-k}$ and expanding ordinary moments in factorial moments proves the upper half of (11) since $P_n\ge1$.

## Lower bound for linear propagation

For the exact linear recursion $h_{j+1}=T_j h_j$ with any nonzero nonnegative initial array as above we have $h_n(0)\ge c'/(n+1)^2$ for large $n$. First, (13) implies that for some fixed $K$ we have $\sum_{i\le K(j+1)}h_j(i)\ge c'/(j+1)$: the complementary first moment is at most $C K^{-a}$ while the full first moment is conserved and positive.

We need $w_j(k)\ge c_R/(j+1)^2$ on $1\le k\le Rj$ for each finite $R$ once $j$ is large enough. This follows from local convergence and strict positivity of $u(1,x)$ on compact intervals. To see the latter, (4) iterated as in the continuity argument gives
$$
 u(t,x)=u(s,x+t-s)+\frac12\int_s^t (u(r,\cdot)*u(r,\cdot))(x+t-r)\,dr,\quad 0<s<t ,
$$
by locally uniform Riemann sums (the accumulated error vanishes). By continuity $u(1,x)>0$ on $[0,\delta]$ for some $\delta>0$ since $u(1,0)=b(b+2)/2$. Positivity on $[0,R)$ at time one implies positivity on $(0,2R)$ at time one by the integral on a short interval before one, using the two inputs near $x/2$. Iteration proves the claim.

Take $\epsilon>0$ small so $K(j+1)\le n/2$ and $2\epsilon<1/4$ for $\epsilon n\le j\le2\epsilon n$ and large $n$. From index $i\le K(j+1)$ at step $j$ require $J_j=n-j-i$ and all later jumps to be zero. This reaches index zero at time $n$ without being killed. The required jump has probability at least $c_\epsilon/n^2$, and $\prod_{r=j+1}^{n-1}\zeta_r/g_r$ is bounded below by a positive constant by (1), (7). Different $j$ specify disjoint last positive jumps. Summing over $i$ and $j$ proves the lower bound.

For $r=1$ this gives $\mathbb E N_n\ge c'P_n/n^2$. Since $\Pr(N_n>0)\le2\Pr(X_{n-1}>0)=O(n^{-2})$, Jensen conditional on $N_n>0$ proves the lower half of (11) for all $r$.
