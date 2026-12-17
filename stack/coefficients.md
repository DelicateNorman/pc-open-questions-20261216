# Extracting the long-wave coefficients

These notes and the [problem](statement.md) use period one, unit tension and mean density one. They also apply to normalized string coordinates in [1, Remark 13.5]. Start with bounded positive piecewise continuous $w$ bounded away from zero. Write $\langle\cdot\rangle$ for averaging over one cell. Let $v$ be the mean-zero periodic solution of $-v''=w-1$ and set
$$
 A=\langle(v')^2\rangle,\qquad B=\langle v^2\rangle,\qquad C=\langle w v^2\rangle .
$$
Then
$$
 r_1=-A,\qquad r_2=2A^2-3B-C.                                      \tag{1}
$$
These are the formulas reported in [1, Remark 13.5]; here is a derivation including the spectral normalization.

Let $\Delta(\lambda)$ denote the **full trace** of one period's transfer on $(y,y')$ for $-y''=\lambda w y$. The determinant is one by the Wronskian, so the Floquet condition is $\Delta(\lambda)=2\cos k$. Near $\lambda=0$,
$$
 \Delta=2-\lambda+c_2\lambda^2-c_3\lambda^3+O(\lambda^4).
$$
Indeed the integral equation with initial data $a,b$ is $y(x)=a+bx-\lambda\int_0^x(x-s)w(s)y(s)\,ds$. Its convergent iterations give analyticity, and the two first-order trace terms add to $-\langle w\rangle$. This proves existence of an even analytic branch through zero with leading term $k^2$. For real small $k$ it is the lowest eigenvalue: the twisted form has numerator $\int|y'|^2$ and denominator $\int w|y|^2$, and zero at $k=0$ is simple and isolated. Alternatively the implicit equation has only one root near zero and no negative eigenvalues are possible. Substituting the series gives
$$
 r_1=c_2-1/12,\qquad r_2=1/360+2c_2r_1-c_3.                            \tag{2}
$$

Write $t=ik$ and $y=e^{tx}u$, normalizing the periodic factor to have mean one. This is analytic at $t=0$: with transfer matrix $H$ choose initial value one and slope $(e^t-H_{11})/H_{12}$, since $H_{12}(0)=1$ and the characteristic equation supplies the second boundary condition. Before normalization the mean of the periodic factor tends to one. Thus $u=1+\sum_{j\ge1}u_j t^j$ with mean-zero periodic coefficients. The equation and its integral are
$$
 (D+t)^2 u=(t^2-r_1 t^4+r_2 t^6+O(t^8))wu,\qquad
 1=(1-r_1t^2+r_2t^4+O(t^6))\langle wu\rangle.
$$
The first three orders of the differential equation give
$$
 u_1=0,\qquad u_2''=w-1,\qquad u_2=-v,\qquad u_3''=2v',\qquad u_3'=2v .
$$
Thus $r_1=\langle wu_2\rangle=-A$ by integration by parts. The fourth order gives
$$
 u_4''=-2u_3'-u_2+wu_2-r_1w=-3v-wv+Aw .
$$
In particular $\langle wu_4\rangle=-\langle vu_4''\rangle=3B+C-A^2$. From the integral equation $r_2=r_1^2-\langle wu_4\rangle$, proving (1). All integrations by parts use periodic first derivatives continuous across the interfaces.

For compliance $L$ and density $\rho$ positive, piecewise continuous and bounded above and away from zero, the time-harmonic equation in a unit cell is $-(y'/L)'=\omega^2\rho y$ with continuous displacement and flux. Set
$$
 \zeta(x)=\frac{\int_0^x L(s)\,ds}{\bar L},\qquad
 w(\zeta(x))=\frac{\bar L\rho(x)}{\bar\rho L(x)},\qquad
 \lambda=\bar L\bar\rho\,\omega^2 .
$$
Here bars are means in $x$. This gives the normalized problem with the same Floquet phase since $d y/d\zeta=\bar L y'/L$. Thus the coefficients above are those of $\lambda/k^2$ in powers of $k^2$, as in [1].

[1] L. Lóczi and D. I. Ketcheson, [arXiv:2612.25594v1](https://arxiv.org/pdf/2612.25594v1), Theorem 3.3 and Remark 13.5.
