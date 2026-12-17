# What is and is not sharp

Use the notation of [the pair bound](pair.md), and define
$$
 L_n=\begin{cases}H/(H-1),&3\le n\le6,\\ 4/H,& n\ge7.\end{cases}
$$
We prove $c_n\ge L_n$ with equality for $n\ge9$; for $3\le n\le8$ we get $c_n<U$. No claim of optimality for the remaining general cases.

## Diagonal jumps

If the jumps are simultaneously unitarily diagonalizable, let $w_i$ be the vector of their entries at site $i$. For a pair put $a=(w_i+w_j)/2$, $d=(w_i-w_j)/2$. By the matrix-unit formula [1, Eq. (23)] the eigenvalue has real part $-2\|d\|^2$ and imaginary part of magnitude at most $2\|a\|\|d\|$. For $d\ne0$ its radius contribution is at most $\|d\|^2+\|a\|^2$; for $d=0$ the mode vanishes. Assign probabilities $t/2,t/2$ to these sites and $(1-t)/k$ to each other site. The variance of the entry vectors is at least
$$
 t\|d\|^2+Ht(1-t)\|a\|^2 ,
$$
by splitting within and between groups and using tracelessness. Choosing $t=\max(1/2,1-1/H)$ proves the bound $L_n\nu$ for this whole class.

For sharpness use [1, Eq. (29) and Appendix B], one jump with entries $1\pm ib$ and $k$ copies of $-2/k$. For $s=b^2>0$ the first pair gives $r=1+s$. At total probability $t$ on the pair the variance is largest at equal weights, so
$$
 \nu=\max_{0\le t\le1}\{ts+Ht(1-t)\}=(H+s)^2/(4H)\quad(0<s\le H).
$$
For $H>2$ set $s=H-2$. For $H<2$ send $s$ down to zero through positive values. These exhaust the integer dimensions in question and give $L_n$. At $s=0$ itself the pair disappears and the nonconstant Hermitian jump gives $R/\nu=1$. In particular the limiting argument does not assert attainment. Since $U=L_n$ for $n\ge9$, this also proves the unrestricted answer in those dimensions.

## Strict gap for the spectrum when $3\le n\le8$

Here $t_*>1/2$. Suppose there is a sequence with $\nu=1$ (scale the jumps), and modes with $r(\lambda)\to U$. Put each orthogonal pair in the first two coordinate directions by a unitary. By unitary mixing and zero padding we may always use $n^2$ jumps: take a singular value decomposition of the matrix whose rows list their entries and retain only its nonzero left singular directions. This preserves both the jump map and $G$. The jumps are bounded: averaging escape over the full sphere gives $\sum_j\|V_j\|_F^2/(n+1)\le1$ by the same moment identity. Thus we can pass to limits of all jumps, the contractions $Y$ and the bounded eigenvalues. Escape remains normalized by uniform convergence on the sphere.

In the limit $g=U$ and $f(t_*)=1$. The strict coefficient for $C$ and the positive coefficients for $D,F$ force $C=D=F=0$. We must have $B>0$, since otherwise $f(1/2)=HA/4>Ht_*(1-t_*)A=1$. Every input with squared mass $t_*$ in the pair must give escape one by continuity and full support of the averaging measure.

Write the two-by-two blocks as
$$
 \begin{pmatrix} a_j+d_j & b_j\\ c_j & a_j-d_j\end{pmatrix}.
$$
For $x=(1,e^{i\phi})/\sqrt2$ the escape has second harmonic coefficient $-t_*^2\sum_j b_j\overline{c_j}/4$, since the $G$ term has only constant and first harmonics. Thus $\sum_j b_j\overline{c_j}=0$. Also $S=\sum_j(|b_j|^2+|c_j|^2)/2>0$: if both off-diagonals vanish, varying $p=|x_1|^2$ gives a quadratic with leading coefficient $-4t_*^2\sum_j |d_j|^2<0$ as $B>0$.

Now $Yv=u$ and $Y^\dagger u=v$ hold in the limit. In the identity for $\lambda+g$ the off-diagonal product vanishes by the harmonic condition. Consequently
$$
 |\lambda+g|=\left|\sum_j\overline{(a_j+d_j)}(a_j-d_j)\right|\le g-S<g .
$$
In particular $\lambda\ne0$, whereas the converging radii require $|\lambda|^2+2g\Re\lambda=0$. This contradiction rules out even a sequence approaching $U$.

## Why the averaging estimate alone stops here

For $3\le n\le8$, choose a diagonal jump with entries $1,1,-2/k,\ldots,-2/k$. Add three jumps supported on the pair, equal to the Pauli matrices times $\sqrt{B/3}$, with
$$
 B=\frac{H(2t_*-1)}{1-2t_*/3}>0.
$$
For each pure qubit, the squared expectations of the three Pauli matrices sum to one, so the escape at mass $t$ is exactly $Ht(1-t)+Bt(1-t/3)$. This concave quadratic peaks at $t_*$. Here $g/\nu=U$ for this plane. For $n\ge9$ the diagonal jump alone gives the same equality with $B=0$. Thus one cannot uniformly improve the estimate on the mean intensity of an arbitrary two-plane; the role of the mode matters.

The example at positive $B$ has only real spectrum: the jumps are Hermitian. On traceless pair operators the decay rate is $4B/3$, on cross-block coherences it is $(H+B)/2$, and on the identity of the pair and all complement operators it is zero. These follow by Pauli conjugation and the fact that the three added jumps vanish on the complement. The disk radius is half the larger decay rate, not $g$.
