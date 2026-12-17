# Marginal dimension: variance across scales

Keep the notation of [the angular estimate](torque.md). Fix $d=4$, $|t|\le L^{-1}$ and $D_4=D$. Use cubes of side at most $\sqrt L$, with $L\ge16$. Then $\|G_C\|_\infty\le D\sqrt{|C|}$ by (2).

## A projection identity

If $C$ is partitioned into equal subcubes $J$, put $S=\sum_J G_J$. Each $G_J$ is centered and symmetric in law by simultaneous flipping. Distinct children are independent. Crucially,
$$
 \mathbb E[G_C\mid\phi_J]=G_J.
$$
To see this in the flipped term, the other variables inside $C$ are still independent Haar after flipping. The tower property handles the unflipped term. Consequently
$$
 \mathbb E G_C^2=\sum_J\mathbb E G_J^2+\mathbb E(G_C-S)^2 . \tag{4}
$$
This uses orthogonality of the residual, not independence between levels.

## Cost when the children have large variance

Choose $0<\epsilon\le1$ and integer $q\ge\sqrt{8/\epsilon}$. Use $q^4$ children obtained by partitioning each side into $q$ parts. Set $Y=S/(D\sqrt{|C|})=\sum_J Y_J$. Then $|Y_J|\le q^{-2}$ and $v=\mathbb E Y^2\le1$. If $v\ge\epsilon$, put $\lambda=4/v$. We have $|\lambda Y_J|\le1/2$. For symmetric $X$ with $|\lambda X|\le1/2$,
$$
 \ln\mathbb E e^{\lambda X}\ge\tfrac38\lambda^2\mathbb E X^2,\qquad
 \ln\mathbb E e^{2\lambda X}\le3\lambda^2\mathbb E X^2.
$$
Indeed use $\cosh x\ge1+x^2/2$ and $\ln(1+z)\ge z/(1+z)$ with $0\le z\le1/8$ for the first; for the second, $\cosh(2x)-1\le4(\cosh(1)-1)x^2\le3x^2$ by the even power series for $|x|\le1/2$.

Independence gives $\mathbb E e^{\lambda Y}\ge e^{3\lambda/2}$ and $\mathbb E e^{2\lambda Y}\le e^{48/v}$. The contribution from $Y\le5/4$ to the first expectation is at most $e^{5\lambda/4}$, at most half the lower bound since $\lambda\ge4$. Therefore Cauchy–Schwarz gives $\Pr(Y>5/4)\ge e^{-48/\epsilon}/4$. On this event $|G_C-S|\ge D\sqrt{|C|}/4$. The normalized residual in (4) obeys
$$
 \frac{\mathbb E(G_C-S)^2}{D^2|C|}\ge \frac{e^{-48/\epsilon}}{64}
 \quad\text{if }v\ge\epsilon . \tag{5}
$$

## Summing

Use any top cube $C_*$ of side $q^k\le\sqrt L$, with $k\ge1$. At level $j=0,\ldots,k$ use side $q^j$, and write
$$
 V_j=\frac{1}{D^2|C_*|}\sum_{C\ \text{at level }j}\mathbb EG_C^2.
$$
These quantities increase weakly and are at most 1. The average of $v$ over parents at level $j$ equals $V_{j-1}$, by independence of children. The fraction of parents with $v\ge\epsilon$ is at most $64e^{48/\epsilon}(V_j-V_{j-1})$ by (4)–(5). Bounding $v$ by 1 there and by $\epsilon$ elsewhere yields
$$
 V_0\le V_{j-1}\le \epsilon+64e^{48/\epsilon}(V_j-V_{j-1}),\qquad
 V_0\le\epsilon+64e^{48/\epsilon}/k .
$$
By the flip identity on single sites and Cauchy–Schwarz,
$$
 \frac1{|C_*|}\left|\sum_{i\in C_*}\mathbb E[X_i F_t]\right|\le D\sqrt{V_0/2}.
$$
Average over translates as in [torque.md](torque.md). For sufficiently large $L$ choose $\epsilon=96/\ln\ln L$, $q=\lceil\sqrt{8/\epsilon}\rceil$ and $k=\lfloor\ln L/(2\ln q)\rfloor$. Then $e^{48/\epsilon}=\sqrt{\ln L}$ and $\sqrt{\ln L}/k=o(\epsilon)$. Hence $|b_t|=O(1/\sqrt{\ln\ln L})$ uniformly over the bonds and the indicated probe interval. No divisibility condition on $L$ is used.
