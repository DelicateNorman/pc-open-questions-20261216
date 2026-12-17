# A screening layer may have flat zeros

Let $n_j=c_j^{-2}$ as in [continuation.md](continuation.md). Suppose the contrast $d=n_1-n_2$ is not identically zero. The following sufficient condition rules out equality of the observations for any nonzero smooth sources in the question.

One can take $D=B$ or any smooth bounded connected $D\subseteq B$ such that the homogeneous transmission fields have equal Cauchy data on $\partial D$. In particular it suffices that a neighborhood of the boundary of $D$ lies in the connected open region of equality of the speeds reaching the exterior, by unique continuation of the difference there. Interchange the indices if necessary. Suppose $d$ is nonzero somewhere in $D$ and either:

1. $d\ge0$ on $D$; or
2. there is a smooth cutoff $0\le\chi\le1$ compactly supported in $D$, equal to one wherever $d<0$, with $\operatorname{supp}\nabla\chi$ compactly contained in an open layer $S\subset D$ where
$$
 d\ge0,\qquad \int_S(\log^- d)^p<\infty\quad\text{for some }p>2.
$$
Here $\log^- t=\max(0,-\log t)$ with value $+\infty$ at zero. The second alternative allows arbitrary sign changes in the core; the contrast may also vanish identically in an outer collar of the observation surface. The condition is on the intervening layer only.

## Proof

At a regular positive parameter $z$ take the matched solutions $W_j$ of the [continuation argument](continuation.md). With
$$
 E_j(v)=\int_D (|\nabla v|^2+z^2 n_j |v|^2)
$$
each $W_j$ minimizes $E_j$ at its trace. The two energies $E_1(W_1),E_2(W_2)$ are equal by the common boundary pairing. Thus
$$
 z^2\int_D d|W_1|^2= E_2(W_2)-E_2(W_1)\le0.               \tag{1}
$$
This already proves the first alternative by unique continuation. The sign uses $W_1$, not $W_2$.

In the second case put $m=\inf_D n_1>0$ and $H=\int_S d |W_1|^2>0$ for any nonzero matched field. Then
$$
 v=|W_1|^2/H,\qquad \Delta v=2|\nabla W_1|^2/H+2z^2n_1 v\ge0 .
$$
The [logarithmic estimate](log.md) bounds $v$ on $\operatorname{supp}\nabla\chi$ by a constant independent of $z$ and the field. Testing the equation against $\chi^2\overline{W_1}$ and taking real parts gives
$$
 \int_D\left(|\nabla(\chi W_1)|^2+z^2 n_1\chi^2 |W_1|^2\right)
 =\int_D|\nabla\chi|^2 |W_1|^2 \le C H .
$$
With $d_-=\max(0,-d)$, the negative contribution in (1) has size at most $\|d_-\|_\infty C H/(z^2 m)$. The positive contribution to the **unscaled integral** is at least $H$, a contradiction for large $z$. Here and in the negative estimate the contributions refer to $\int_D d|W_1|^2$ before multiplying by $z^2$. The continuation argument supplies arbitrarily large such parameters.

If $d\ge d_0>0$ on $\operatorname{supp}\nabla\chi$, there is a simpler bound, without a logarithmic estimate: use $\int_{\{d>0\}\cap D}d|W_1|^2$ in place of $H$ and take $C=\|\nabla\chi\|_\infty^2/d_0$.
