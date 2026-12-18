# Finite-chain response

Write $G=I+\delta H_1+\delta^2 H_2+\cdots$ as in [the folded form](fold.md). For fixed $m$ we claim
$$
 F_m(\delta)=1-\tfrac12m^2\delta+
 \frac{m(11m^3+8m^2+m-2)}{72}\delta^2+O_m(\delta^3).
$$
No uniform bound on the remainder is inferred from this calculation.

By folding and averaging the two ordered products over common spin rotations,
$$
 H_1 I=\frac23\sum_{j=1}^m c_j\mathbf J_j^2,\qquad
 c_j=2\ (j<m),\quad c_m=1.
$$
Indeed $J^+J^-$ is the sum of two transverse squares plus a linear $J^z$; reversing the order flips the linear term. The linear terms average to zero. Normalized trace gives $\tau_m(\mathbf J_j^2)=3j/4$ and
$\mathrm{Cov}(\mathbf J_i^2,\mathbf J_j^2)=3r(r-1)/8$ for $r=\min(i,j)$: only identical unordered site pairs in the expansions contribute, each with variance $4\cdot3/16$. Hence $\tau_m(H_1 I)=m^2/2$ and
$$
 \|H_1 I\|_2^2=\frac{m^4}4+\frac13\sum_{r=1}^m(r-1)(2m-2r+1)^2 .
$$
The nested state's own dressed norm is the permanent of the identity plus $\delta/2$ times the matrix of common interval lengths $d_{\min(i,j)}$, $d_i=2i-1$, numbering from inside outward. Thus
$$
 \langle I,H_2 I\rangle=\tfrac14\sum_{i<j}(d_i d_j+d_i^2).
$$
Subtract this from the preceding squared norm by the inverse expansion; summing gives the claim. At $m=1$ it gives the first terms of $1/(1+\delta/2)$. See [spin.py](spin.py) and [rumer.py](rumer.py) for two independent finite constructions.
