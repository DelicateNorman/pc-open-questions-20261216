# A quantitative improvement for dimensions three through eight

Use [the pair notation](pair.md), with pair basis $u,v$ and two-by-two blocks as in [the sharpness argument](sharp.md). Set
$$
 S=\tfrac12\sum_j (|b_j|^2+|c_j|^2),\quad
 \delta=S-\left|\sum_j\overline{c_j} b_j\right|,\quad
 \ell=g-r(\lambda) .
$$
Thus $0\le\delta\le S\le B$ and $\ell\ge0$.

## Two costs of off-diagonal mixing

First, expand $\lambda+g=\sum_j(V_j u)^\dagger Y(V_j v)$. The $P,P$ terms are bounded in modulus by $A+\sum_j|d_j|^2+S-\delta$ since the compression of $Y$ to $P$ has rows $(0,1)$ and $(y,0)$ with $|y|\le1$. The $Q,Q$ terms cost at most $C$ by Cauchy–Schwarz. For the two cross terms, components along $u$ on the left and along $v$ on the right drop out by the singular pair identities. The remaining terms cost at most
$$
 \sum_j\left(|c_j|\|C_jv\|+|b_j|\|C_ju\|\right)\le2\sqrt{SC}.
$$
Here $C_j$ acts on the two-dimensional input. It follows that
$$
 \delta\le g-|\lambda+g|+2\sqrt{BC}\le 2\ell+2\sqrt{BC},
$$
since $2\ell=(g-|\lambda+g|)(g+|\lambda+g|)/(-\Re\lambda)$ and $-\Re\lambda\le g+|\lambda+g|$.

Second, keep the complement and relative phase averages of [the pair bound](pair.md) but draw $x$ equiprobably from $(u\pm e^{i\phi}v)/\sqrt2$. This still has $\mathbb E xx^\dagger=I_2/2$. Choose $\phi$ minimizing $\sum_j|b_je^{i\phi}+c_je^{-i\phi}|^2/4$; its minimum is $\delta/2$. The only change to $f(t)$ is to replace the subtracted $t^2B/3$ by $t^2\delta/2$. In particular when $C=0$, at $t=\max(1/2,1-1/H)$ this yields
$$
 \nu\ge (A+B)/L_n-t^2\ell\ge r(\lambda)/L_n
$$
since $t^2\le1/L_n$. Thus to beat the diagonal lower bound a mode must leak out of its selected plane.

## Combining the averages

Use the first ensemble with weight $9/10$ and the second with weight $1/10$, dropping the nonnegative $D,F$ terms. Using the estimate on $\delta$ and $\sqrt{BC}\le B/6+3C/2$, we obtain
$$
 \nu\ge Ht(1-t)A+
 t(1-19t/60)B+
 t(1-(1-t)/k-3t/20)C-
 t^2\ell/10.
$$
Set $t=(H-1)/(H-19/60)$ and $\beta=Ht(1-t)=t(1-19t/60)$. In the six dimensions considered $1/2<t<t_*$ (the smallest $H$ is $16/9$). The coefficient of $C$ exceeds $\beta$: the difference divided by $t^2$ is
$$
 1/6-(1-t)/(kt)=1/6-41k/[240(k+1)]>0 \quad (1\le k\le6).
$$
Since $\beta>t^2/10$,
$$
 \nu\ge\beta g-t^2\ell/10\ge\beta r(\lambda),\qquad
 c_n\le 1/\beta < U.
$$
This proves a quantitative version of the strict separation in [the compactness proof](sharp.md). The mixing weight was chosen for simple arithmetic; it is not optimized.
