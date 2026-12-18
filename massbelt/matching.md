# Independent circular control

The quasimode proof does not rely on solving the circular eigenvalue equation. As a separate check, [annulus.py](annulus.py) brackets one actual eigenvalue for selected annuli. Work in the $k=0$ angular channel (upper component independent of angle) with spinor $(v(r),i e^{i\theta}u(r))^T$. In a region of constant mass $M$, substitution gives
$$
 v''+v'/r=(M^2-E^2)v,\qquad u=-v'/(E+M).
$$
For $|E|<|M|$ put $q=\sqrt{M^2-E^2}$. Take columns
$$
 I_M=(I_0(qr),-q I_1(qr)/(E+M))^T,\quad
 K_M=(K_0(qr),q K_1(qr)/(E+M))^T
$$
in terms of the modified Bessel functions. The core and tail have mass one and the annulus mass $-1/2$. At its inner radius let $c$ be the regular core column and $A,B$ the two belt columns. At its outer radius let $d$ be the decaying exterior column and $C,D$ the two belt columns. Using $[a,b]=\det(a,b)$, matching the **spinor**, not both derivatives of its upper component, requires
$$
 [c,B][C,d]+[A,c][D,d]=0 .
$$
Indeed Cramer's rule at the inner circle has common denominator $[A,B]\ne0$. A match gives an $H^1$ spinor by continuity, regularity at zero and exponential decay.

The program uses the scaled columns $e^{-qr}I_M,e^{qr}K_M$ for both regions. After removing a common positive exponential the second product alone needs a factor $\exp(-2qW)$ with $q$ from the annulus. The scalar determinant is continuous in all tested energy intervals, which avoid both mass thresholds. For $\lambda=2^{-n}$ use the radius and thickness of [edge.md](edge.md) with $\epsilon=1/20$. Arb ball enclosures give strict opposite signs at $0.9\lambda$ and $\lambda$ for $n=32,64,256,1500$. For $n=12,20$ the tested sign change instead brackets a level between $\lambda$ and $2\lambda$. These brackets do not assert uniqueness, a lower bound on the spectral gap, or optimality for this choice of potential.
