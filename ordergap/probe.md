# Numerical stress test outside the single-mode hypothesis

Use three orthogonal blocks with ranks $N_i=Nx_i$, $w_i=\sqrt{x_i}$. Write $g_{ij}$ for the block couplings as in [the two-block example](blocks.md), with diagonal entries the within-block couplings. Let $A_{ij}=Nw_i w_j g_{ij}$ and $d_i(A)=A_{ii}/x_i$. Contracting the three pairings gives
$$
 A=A^2+C(A)/N,\quad C_{ij}(A)=
 \left[2d_i(A)+2d_j(A)+4A_{ij}/(w_i w_j)\right] A_{ij}.
$$
For $i=j$ the correction is $8d_i(A)A_{ii}$. Since $A$ commutes with $C(A)$, a limiting rank-two projector $P=I-uu^t$ with $u$ a unit vector must satisfy $PC(P)u=0$. We look for positive $u$ so that $w$ plus a nonnegative displacement can lie in the kernel. This condition is used for seeding the finite equations, not as a sufficient existence test.

With $y_i$ twelve times the squared block length, put $z_i=y_i/(Nw_i)$. The objective $L+24U$ equals
$$
 N(w+z)^t A(w+z)+4\sum_i d_i(A) w_i z_i+2\sum_i d_i(A)x_i.
$$
For a smooth branch $A=P+O(1/N)$, a trial $w+z=t u$, $t=\max_i(w_i/u_i)$, gives the estimate
$$
 \frac{t^2 u^t C(P)u+4t\sum_i d_i(P)w_i u_i-2\sum_i d_i(P)x_i}{w^t P w}
$$
for the trial scaled gap, when $Pw\ne0$. Indeed $N\|Au\|^2\to0$. We use this as a diagnostic. At finite ranks we solve for $A$ separately, require numerical positive definiteness, use $B_i=\sum_j N_jg_{ij}+2g_{ii}$, and enumerate supports with $y\ge0$, $B+gy\ge0$ and complementary slackness.

The [run](trace.jsonl) retained 24 samples, grouped by primitive size triple and trial estimate rounded to three decimals. The smallest estimate was about 77.085 for proportions $2:25:25$, versus about 77.085 in the direct calculation at $N=5{,}200{,}000$. This is a limited floating-point search. It does not guarantee exact roots or smooth branches, detect every solution, or supply a lower bound.
