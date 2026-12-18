# Determinant and explicit truncation error

Use the [normal mode equations](model.md). For any complex $\sigma$ define $v=Aw$, $Y=(A+\sigma/p)v=Rq\theta$. In the order $w,w',v,v',Y,Y'$ (indices 0 to 5), integrate
$$
 w''=q w-v,\qquad v''=(q+\sigma/p)v-Y,\qquad
 Y''=(q+\sigma)Y-Rq(z-1+d)w .
$$
The three columns have initial data $e_2,e_3,e_5$. Let $D(z)$ be the determinant on rows $0,1,4$. Then $D(1)=0$ exactly for a nonzero solution with both wall conditions. This function is entire in $z$ and in the spectral parameter. For the compactification use $\sigma=\mu\lambda$ and $\sigma/p=(1-\mu)\lambda$ even at the two limiting values of $\mu$.

## Minors

The 20 increasing triples give coordinates of the exterior product of the columns. Only 235 starts at 1. A term $M_{ts} y_s$ in $y_t'$ moves an occupied index $s$ to a vacant index $t$ in the exterior system, with a sign for each occupied index crossed. All moves are adjacent except $0\to5$, which crosses two when allowed, hence no extra minus sign. This gives [the graph](minors.py); 014 is the output.

For the exterior system $U'=(M_0+zM_1)U$, ordinary Taylor coefficients satisfy
$$
 (n+1)U_{n+1}=M_0 U_n+M_1 U_{n-1},\qquad U_{-1}=0.
$$
Thus a term in degree $n$ contributes through the constant matrix to degree $n+1$, through the linear matrix to degree $n+2$. For integer work with $n! U_n$ the two **forward** multipliers become 1 and $n+1$. The linear term has the minus sign from $-Rqz$. The temporal checker instead uses ordinary coefficients, adding the linear term to the waiting buffer for the next iteration before division there.

## A uniform tail for the continuum problem

Let $Q$ bound the magnitudes of $q,q+\sigma/p,q+\sigma$. Choose positive integers $L,B$ so that
$$
 Q+B\le L^2,\qquad Rq(4-d)\le (L^2-Q)B^2 .
$$
Divide the six coordinates by the respective factors $1,L,B,LB,B^2,LB^2$. For $|z|\le3$ the scaled first-order matrix has absolute row sums at most $L$: the last row uses $|z-1+d|\le 4-d$. Its exterior generator therefore has row sums at most $3L$. Along any radial segment from zero the fundamental solution of the exterior system is bounded in maximum row-sum norm by $\exp(9L)$. Returning to the original determinant brings in the ratio of output to initial scaling products, $1/(LB^2)\le1$.

Cauchy's estimate on radius 3 bounds the tail at 1 past degree $N$ by
$$
 e^{9L}\sum_{j>N}3^{-j} < (11/4)^{9L}/(2\cdot3^N).
$$
Both programs check that this last expression is below $10^{-16}$ using integers. It controls the determinant itself, not just three individual columns.

## Temporal disks

In [modes.py](modes.py) use $\sigma=x+iy+r t$, $|t|\le1$, and $Q=q+(|x|+|y|+r)\max(1,1/p)$. The coefficients of the truncated determinant in $t$ are enclosed with complex balls (400 bits). For $P(t)=\sum P_jt^j$ check
$$
 |P_1|>|P_0|+\sum_{j\ge2}|P_j|+10^{-16}.
$$
Rouché's theorem gives exactly one zero, counted with multiplicity, in the open disk. A real center then forces a real zero by conjugation. A disk strictly away from the real axis has a conjugate partner. Require $|x|>r$, and for $y\ne0$ require $|y|>r$, to distinguish the four classes of witnesses. This test is sufficient, not a general decision procedure. A rapidly decaying pair cannot be used to disprove stationary onset.
