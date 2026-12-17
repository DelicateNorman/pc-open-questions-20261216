# An explicit finite-charge estimate

With $E_M=E_Z(M)$ in atomic units, let $M=Z-q$, $1\le q\le Z$. We claim
$$
 E_M-E_{M+1}>\frac{q^2}{384Z^{2/3}}.                                         \tag{3}
$$
This is not uniform in $Z$ for fixed $q$. Our proof averages insertion orbitals, as distinct from removing all electrons near an insertion center. For context compare [3, §13] in the [sources](statement.md), where a different insertion argument gives a uniform positive first-ionization constant.

## Choose a shell

For $M=0$ use $I=Z^2/2$. Otherwise use the [insertion identity and total cost](insertion.md). Write $Q(s)=q+\frac12\int_{|x|\ge s}\rho(x)\,dx$. Start at $r_0=64 Z^{2/3}/q$ and take the first $r=r_0/4^j$, $j\ge0$, with $Q(r)\le4Q(4r)$. This terminates since $Q(s)\le Z$ and each failure multiplies the next outer value by more than four. Writing $Q=Q(4r)$, the preceding failures imply
$$
 Q\ge4^j q,\qquad rQ\ge64 Z^{2/3},\qquad
 \int_{|x|\ge r}\rho\le8Q.
$$
On radii $s\in[r,2r]$ the spherical average of $-Z/|x|+\rho*|\cdot|^{-1}$ is at most $-Q/s\le-Q/(2r)$. Indeed an electron at radius $l$ contributes $1/\max(l,s)$ to the average by Newton's theorem. This is at most $1/(2s)$ for $l\ge4r$ and at most $1/s$ otherwise. No radial symmetry of the ground state is needed.

## Average the momenta

Use $\eta(x)=\sin(\pi(|x|/r-1))$ for $r\le |x|\le2r$ and zero otherwise. Average (1) in [insertion.md](insertion.md) over the two spins and $|p|\le\sqrt{Q/(2r)}$ with measure $dp/(2\pi)^3$. In terms of
$$
 A=4\pi(7/6-1/(4\pi^2)),\qquad B=4\pi^3(7/6+1/(4\pi^2)),
$$
one has $\int\eta^2=Ar^3$ and $\int|\nabla\eta|^2=Br$. Thus the integrated trial norm squared is
$$
 D=\frac{A}{3\pi^2 2^{3/2}}(Qr)^{3/2}.
$$
The kinetic energy divided by $D$ equals $3Q/(20r)+B/(2Ar^2)$ by the quadratic momentum average in the ball. The integrated removal cost is at most $8Q(Z/r+\pi^2/(2r^2))$ by (2). Inserting these estimates and dropping the nonpositive exchange term in (1) gives
$$
 \frac{I}{Q/r}\ge
 \frac12-\frac3{20}-\frac B{2ArQ}-\frac{8(Z+\pi^2/(2r))}D .
$$
Indeed $-ID$ bounds the integrated addition form from below, including for zero insertion vectors.

Using $B/(2A)<21/4$, $A/(3\pi^2 2^{3/2})>17/100$, $\pi^2<10$, $rZ\ge rQ\ge64 Z^{2/3}$, the last expression is at least
$$
 \frac12-\frac3{20}-\frac{21}{4\cdot64}
 -\frac{8(1+5/64)}{(17/100)512}
 =\frac{14699}{87040}>\frac16 .
$$
Since $Q/r\ge q/r_0$, this proves (3). The [rational checker](verify.py) also verifies the constants.

## Consequences

Summing (3) from $q=1$ to $k$ gives
$$
 I_k(Z)=E_Z(Z-k)-E_Z(Z)>
 \frac{k(k+1)(2k+1)}{2304 Z^{2/3}}>\frac{k^3}{1152 Z^{2/3}}.
$$
Thus $k\ge6 Z^{1/3}$ suffices for $I_k(Z)>k/32$, including equality in the cutoff condition. Moreover, **using** the large-removal theorem reported in [4, Theorem 1.1], any sequence of violations must have bounded $k$. Otherwise pass to a subsequence with $k\to\infty$; the cutoff forces $Z>k^3/216$, so $Z/k\to\infty$. Then $I_k(Z)/k$ would diverge by that theorem, a contradiction. This last consequence does not give an explicit universal cutoff in $k$. Neither (3) nor that asymptotic result settles the fixed-$k$ requirement for all $Z$.
