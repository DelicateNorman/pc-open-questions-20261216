# A disk from an orthogonal pair

We use the notation in the [question](statement.md). The bounds here and in [the second part](sharp.md) are proposed results for review. We modify the maximal-singular-vector argument in [1, Theorem 2.2]. Only the *observable* is recentered; the traceless jump operators are never shifted.

## Centering

For an eigenvalue of the generator take its conjugate $\lambda\ne0$ and an eigenmatrix $Z$ of the Hilbert–Schmidt adjoint with that eigenvalue. Since $\mathcal L^\dagger(I)=0$, $Z$ is nonscalar. Choose $c\in\mathbb C$ minimizing $\|Z-cI\|_{\rm op}$ (continuous, coercive). Set
$$
 s=\|Z-cI\|_{\rm op}>0,\quad Y=(Z-cI)/s.
$$
There are **orthogonal** unit vectors $u,v$ with $Yv=u,\ Y^\dagger u=v$. Indeed, in the top right singular space $E=\ker(I-Y^\dagger Y)$, consider the numerical range $\{v^\dagger Yv:v\in E,\ \|v\|=1\}$. It is compact and convex: for any two vectors compress to their span; in two dimensions the expectations are an affine real-linear image in the plane of the unit Bloch sphere, hence also of its ball (the linear part has a kernel). If zero were absent, some $|z|=1$ would give $\Re(\bar z v^\dagger Yv)>\epsilon>0$ throughout that unit sphere in $E$, hence also in a neighborhood on the full unit sphere. For small $h>0$,
$$
 \|(Y-hzI)v\|^2=\|Yv\|^2-2h\Re(\bar z v^\dagger Yv)+h^2
$$
is uniformly below one there and also on the compact complement by the strict gap in $\|Yv\|$ there. This contradicts minimality. Choose $v$ giving zero and put $u=Yv$.

Let $P$ project onto this pair and $Q=I-P$. With $G=\sum_j V_j^\dagger V_j$, put $g=\operatorname{tr}(PG)/2$. Although $Y$ need not be an eigenmatrix, the scalar term in $\mathcal L^\dagger(Y)=\lambda(Y+cI/s)$ drops out between $u$ and $v$. Thus
$$
 \lambda+g=\sum_j(V_j u)^\dagger Y(V_j v),\qquad
 |\lambda+g|\le\sqrt{(u^\dagger Gu)(v^\dagger Gv)}\le g .
$$
As a consequence $\Re\lambda<0$ and $r(\lambda)=|\lambda|^2/(-2\Re\lambda)\le g$. This is a bound mode by mode; $P$ can change with the mode.

## Escape averaged over two subspaces

Write $k=n-2$, $H=(n/k)^2$. In the decomposition $P\oplus Q$ write for each jump
$$
 V_j=\begin{pmatrix}
 a_j I_2+B_j & D_j\\ C_j & -2a_j I_k/k+F_j
 \end{pmatrix},\qquad \operatorname{tr}B_j=\operatorname{tr}F_j=0 .
$$
Let $A=\sum_j|a_j|^2$, $B=\sum_j\|B_j\|_F^2/2$, $C=\sum_j\|C_j\|_F^2/2$, $D=\sum_j\|D_j\|_F^2/k$, $F=\sum_j\|F_j\|_F^2/k$ with Frobenius norms. In particular $g=A+B+C$.

Take $\psi=\sqrt t\,x+\sqrt{1-t}\,e^{i\theta} y$ for independent uniform unit vectors in the complex subspaces $P,Q$ and an independent uniform phase. Write $f(t)$ for its mean escape. In dimension $d$, $\mathbb E xx^\dagger=I/d$ and for traceless $M$,
$$
 \mathbb E|x^\dagger Mx|^2=\|M\|_F^2/[d(d+1)].
$$
Indeed, normalized independent circular complex Gaussians have independent uniform phases and squared moduli uniform on the simplex (normalize independent unit exponentials). The latter have second moments $(1+\delta_{ij})/[d(d+1)]$ by elementary integration, giving the formula by phase averaging, also valid for $d=1$.

In $\mathbb E\sum_j|\psi^\dagger V_j\psi|^2$, the squared scalar contribution is $[t-2(1-t)/k]^2 A$; the centered diagonal blocks contribute $t^2 B/3+(1-t)^2 F/(k+1)$, and the off-diagonal blocks contribute $t(1-t)(C/k+D/2)$, since opposite phase harmonics do not interfere. Subtraction from $\mathbb E\psi^\dagger G\psi$ gives exactly
$$
\begin{aligned}
 \nu\ge f(t)={}&Ht(1-t)A+t(1-t/3)B+t(1-(1-t)/k)C\\
 &+(1-t)(1-t/2)D+(1-t)(1-(1-t)/(k+1))F .
\end{aligned}
$$

Put $t_*=\max\{1/2,(H-1)/(H-1/3)\}$ and $U=1/[Ht_*(1-t_*)]$. Then $1-t_*/3\ge H(1-t_*)$ and $t_*/3>(1-t_*)/k$: for the latter use $t_*/(1-t_*)\ge3(H-1)/2>3/k$. Hence
$$
 r(\lambda)\le g\le U\nu .
$$
For $n\ge9$ one has $H\le 5/3$ and $U=4/H$. This cutoff follows by expanding $3n^2\le5(n-2)^2$ with $n\ge3$. The argument uses neither a lower bound on $|\lambda|$ nor continuity of the radius at a zero mode.
