# How rough would an obstruction have to be?

For the [map in the question](statement.md) write $q_i(z)$ for the first coordinate of $T^iz$, and $\mu$ for Lebesgue probability measure. For a function $f$ put
$$
 P_r(t)=\|f(q,p+t)-f(q,p)\|_r,\qquad
 Q_r(h)=\|f(q+h,p)-f(q,p)\|_r .
$$
We give two necessary conditions for failure of the conjecture. In particular these improve the regularity requirement of the elementary $H^1$ argument in [Degli Esposti, Proposition 1](https://arxiv.org/pdf/2610.34179v2) for the obstruction under study. They do not establish ergodicity.

**Claim.** Let $\alpha$ be irrational and $f\in L^2(\mathbb T^2)$ a nonconstant $T^2$-invariant function. Then

1. $P_1(t)\ge c_f |t|^{4/5}$ for all sufficiently small nonzero $t$, with $c_f>0$.
2. With $a_j=2^{j/2}P_2(2^{-j})$, one has $\liminf_{N\to\infty}\sum_{j=N+1}^{2N}a_j>0$.

The first conclusion applies also to nonconstant invariant $L^1$ functions. For an indicator, $P_1(t)$ is exactly the area of a symmetric difference. The second conclusion excludes even a directional regularity assumption, with no regularity in $q$ required; see §4.

## 1. Horizontal displacement and a vertical exception

The map is invertible and preserves area: undo the shear by taking the old position $q-p$, then subtract the kick at that position from the current momentum. Each of these triangular operations preserves Haar probability by translation on fibers.

We may take $f$ bounded by $K>0$. Indeed for general $f$ use a nonconstant radial truncation to a disk in $\mathbb C$. These contractions preserve invariance and can only decrease translation norms. They converge to $f$ in its original space, so at least one is nonconstant.

For irrational $\alpha$ any invariant function depending only on $p$ is constant. To see this, for almost every $p$ the first two symbols can both be positive on a set of $q$ of positive length. It is the overlap of two half circles offset by $p+\alpha$, zero only at offset $1/2$. Invariance under $T^2$ and Fubini give $f(p+2\alpha)=f(p)$ almost everywhere and the irrational rotation is ergodic.

A nonconstant invariant $f$ therefore has a nonzero Fourier coefficient at some $(k,l)$ with $k\ne0$. For $0<h\le1/(2|k|)$ we have
$$
 Q_1(h)\ge |e^{2\pi i k h}-1|\,|\widehat f(k,l)|\ge A h,\qquad
 A=4|k|\,|\widehat f(k,l)|>0 .
$$
Here and below the constants refer to the bounded truncation if one is needed. It suffices to consider positive increments by translation invariance.

## 2. Two comparisons

Fix an even $n\ge2$, $0<h\le1/2$, $t=h/n$ and put
$$
 B_w=[1/2-w,1/2)\ \cup\ [1-w,1),\qquad 0\le w\le1/2 .
$$
This is exactly the set on which shifting position forward by $w$ changes the symbol. All our comparisons are almost everywhere. Define
$$
 E_n=\bigcup_{i=1}^{n-1}\{q_{-i}\in B_{(n-i)t}\},\qquad
 F_n=\bigcup_{j=0}^{n-1}\{q_j\in B_{(n-j)t}\}.
$$

Starting at $T^{-n}z$ and increasing momentum by $t$ leaves all $n$ kicks unchanged outside $E_n$: before the first kick positions coincide, then at time $-i$ the position offset is $(n-i)t$. This follows by induction up to first disagreement. Thus the perturbed endpoint is $z+(h,t)$. Starting instead at $T^nz$ and decreasing momentum by $t$, we undo the shear **before** evaluating the old kick. The position offsets when checking the symbols are $t,2t,\ldots,nt$, so outside $F_n$ the backward endpoint is $z+(h,-t)$.

On any measurable subset $S$ of the complement of $E_n$ this gives
$$
 \int_S |f(z+(h,0))-f(z)|\,d\mu
 \le 2P_1(t),\qquad
 \int_S |f(z+(h,0))-f(z)|\,d\mu
 \le 2\mu(S)^{1/2} P_2(t).
$$
Indeed insert the intermediate value $f(z+(h,t))$, and pull the difference from $f(z)$ back to $T^{-n}z$ by invariance under even iterates. Both resulting vertical differences use area-preserving changes of variables. The same bounds hold on subsets of the complement of $F_n$ by the backward argument.

The union bound gives $\mu(E_n)\le(n-1)h$, $\mu(F_n)\le(n+1)h$. For their intersection use the joint estimate for measurable arcs or unions of arcs $A_0,A_1$,
$$
 \mu\{q_{-i}\in A_0,\ q_j\in A_1\}
 \le \left(1+\frac{d(d+1)}2\right)|A_0|\,|A_1|,
 \qquad d=i+j>0 .
$$
Shift time to $-i$. The position $d$ steps later is
$$
 q_d=q+d p+\alpha W\pmod 1,\qquad
 W=\sum_{\ell=0}^{d-1}(d-\ell)\theta(q_\ell),
$$
where reduction modulo one applies to the position, and $W$ is an integer. The signed sum has at most $1+d(d+1)/2$ values by parity. For each possible value, ignore its itinerary restrictions: at each fixed $q$ the term $d p$ is uniform on the circle. Summation gives the inequality, without any independence assumption.

Since $1\le d\le2n-2$, the factor is at most $2n^2$. Summing products of strip widths therefore gives
$$
 \mu(E_n\cap F_n)\le 2 n^2(n-1)(n+1)h^2\le2n^4h^2 .
$$

## 3. The $L^1$ modulus

Use the first estimate on $E_n^c$ and on $E_n\setminus F_n$, and the bound $2K$ on their uncovered remainder. For all sufficiently small $h=nt$,
$$
 A h\le Q_1(h)\le4P_1(t)+4K n^4 h^2.
$$
Put $\eta=(A/(8K))^{1/5}$ and choose the largest even $n\le\eta t^{-1/5}$. For small $t$ it is at least $\eta t^{-1/5}/2$, $h\to0$ and $4K n^4 h\le A/2$. Thus $P_1(t)\ge A\eta t^{4/5}/16$.

In particular, there can be no such function with bounded variation in momentum: a finite distributional $p$ derivative gives $P_1(t)\le |t|\|D_p f\|_{\rm TV}$ by smoothing and integrating. This also excludes invariant sets of finite perimeter except for null or conull sets.

## 4. Dyadic comparisons and directional Sobolev regularity

Take $h=2^{-N}$. For each endpoint, use the largest $n=2^j$, $1\le j\le N$, for which the forward comparison succeeds. No nesting of good sets is assumed. For $j<N$ the set assigned to $j$ lies in $E_{2^{j+1}}$ and has area at most $2^{j+1}h$; the bound holds also for $j=N$ since it then exceeds one. The unassigned set lies in $E_2$ of area at most $h$. There, try the backward comparison at $n=2$, leaving at most $32h^2$ uncovered by §2. Applying the $L^2$ estimate on each assigned set gives
$$
 A \le Q_1(h)/h
 \le 2\sqrt2\sum_{j=1}^N a_{N+j}+\sqrt2\,a_{N+1}+64K h .
$$
This proves claim 2.

For instance $\sum_{j\ge1}a_j<\infty$ suffices for constancy. More generally, any nonconstant invariant function must have
$$
 \sum_{j\ge1}\frac j{\log(e+j)}a_j^2=\infty .
$$
Indeed by Cauchy–Schwarz the weighted sum on $(N,2N]$ is at least a constant divided by $\log(e+2N)$ for all large $N$. Sum on disjoint blocks with $N=2^u$. These lower bounds transfer from the truncation to the original function.

In particular the directional Fourier sum
$$
 \sum_{k,l\in\mathbb Z}|l|
 \frac{\log(e+|l|)}{\log(e+\log(e+|l|))}
 |\widehat f(k,l)|^2
$$
must diverge. By Parseval the preceding dyadic sum weights each coefficient by
$$
 \sum_{j\ge1}\frac j{\log(e+j)} 2^j |e^{2\pi i l/2^j}-1|^2.
$$
This is zero at $l=0$. Otherwise split at $J=\lceil\log_2(2+|l|)\rceil$. Up to $J$ use the bound 4 on the squared modulus and the increasing weight $j/\log(e+j)$. Above $J$ use $(2\pi l/2^j)^2$ and $\sum_{j>J} j 2^{-j}=(J+2)2^{-J}$. The total is at most a universal constant times $|l|J/\log(e+J)$, giving the stated implication.

Thus directional $H^s$ in momentum alone, for any $s>1/2$, suffices for constancy. We do not conclude this for bare $H^{1/2}$. If the symbol were a measurable coboundary $\theta=g-g\circ T$ with a real transfer, then $e^{i\pi g}$ would be a nonconstant invariant of $T^2$ as it flips sign under $T$. Its translation differences are at most $\pi$ times those of $g$. Hence the same two obstructions apply to such transfers when the corresponding norms exist.

Irrationality cannot simply be removed: if $\alpha=a/b$, $e^{2\pi i b p}$ is a smooth invariant of $T$. And isolated periodic trajectories are no contradiction to the claim, which concerns Lebesgue classes. For exact finite checks of the comparisons, see the [reproduction notes](README.md).
