# The zero-field replica suffices in dimensions one and two

Here is a direct application of the McBryan–Spencer complex translation method [5]. Use any fixed bonds and $d\le2$. Let $x\ne y$ and put $R=\min(\operatorname{dist}_\infty(x,y),\lfloor L/4\rfloor)$ in periodic distance, taking $L\ge4$. In the numerator of the zero-field correlation $\langle e^{i(\psi_x-\psi_y)}\rangle_{A,0}$ translate every integration contour by $i a_z$, where
$$
 a_z=c\ln\frac{R+1}{1+\min(\operatorname{dist}_\infty(x,z),R)},\qquad
 c=\min(1,1/(64\beta)).
$$
The integrand is entire and periodic in each angle. The observable gains a factor $e^{-a_x+a_y}$; the real part of a cosine on a bond gains at most $\cosh(a_z-a_{z'})-1\le(a_z-a_{z'})^2$, since the difference has modulus at most one. This bound is independent of the bond phase. The remaining real weight integrates to the original partition function.

Only edges between successive shells $k,k+1$ for $0\le k<R$ contribute. At most $32(k+1)$ edges leave shell $k$ toward the next (at most $8(k+1)$ sites and degree at most four), each with difference at most $c/(k+1)$. Thus
$$
 |\langle e^{i(\psi_x-\psi_y)}\rangle_{A,0}|
 \le \exp[-c\ln(R+1)+32\beta c^2(1+\ln R)]
 \le e^{c/2}(R+1)^{-c/2}.
$$
Conditional independence bounds each two-site summand of the squared overlap by this modulus, as the field-replica correlation has modulus at most one. The fraction of pairs at any bounded distance goes to zero; the rest are controlled by the displayed decay. This proves the full assertion for $d\le2$, even for $h=0$ and arbitrary fixed bonds. For $d=3,4$ the shell count here is insufficient.
