# Small rings I: uniform transition energies

Use [the root equations](roots.md), $q=2\pi/\Lambda$, $c=\Lambda/N$, and $0\le p<N$. Kaneko, Motegi and Sato (KMS), [Appendix B.3, pp. 50–52](https://arxiv.org/pdf/2611.25343v1), give the first energy terms in a **fixed** particle number expansion. Here we need remainder control as $N$ grows. For $q\ge12$ put
$$
C^0_p=2p(N-p)/N,\qquad W_p=E_p-q^2p-(N-1)-C^0_p .
$$
We claim
$$
W_p\le 37N/q^2,\qquad |W_{p+1}-W_p|\le1700/q^2\quad (p+1<N).
$$
The second bound does not follow by differencing an extensive error estimate.

**Residual rapidities.** Write $x_j=q t_j+r_j$, $t_j=1_{\{j>N-p\}}$. For $j>l$ let $g_{jl}=x_j-x_l$ and $\alpha_{jl}=\arctan(c/g_{jl})$; extend $\alpha$ antisymmetrically with zero diagonal. Then
$$
r_j=(2/\Lambda)\sum_l\alpha_{jl},\quad \sum_j r_j=0,\quad
\sum_j r_j^2\le N-1,\quad |r_j|\le 3.
$$
Indeed, for $j>l$, $r_j-r_l\le g_{jl}$, so pairing the two orientations in $\Lambda\sum r_j^2$ bounds each pair by $2c$. For the maximum apply the moment recursion of [roots.md](roots.md) to $h_j=(r_j)_+$: a negative difference of powers may be dropped and a positive one uses $h_j-h_l\le g_{jl}$. For the other sign use $(-r_j)_+$ and reverse the pair differences. This works without assuming the residuals are sorted. When $p$ is increased by one, the $x_j$ all increase, so only the one index whose $t_j$ changes can have a negative residual increment. The zero sum and the bound by 3 imply $\sum_j|\Delta r_j|\le12$.

**Internal term.** Multiplying by $x_j$ gives
$$
E_p=q^2 p+C_p+S_p,\qquad C_p=q\sum_{t_j=1}r_j,\qquad
S_p=\frac{2}{\Lambda}\sum_{j>l}g_{jl}\alpha_{jl}.
$$
We have $0\le N-1-S_p\le\Lambda^2/8$. To see this, first note
$$
2\sum_{j>l}\alpha_{jl}^2\le\sum_j\Big(\sum_l\alpha_{jl}\Big)^2
=\frac{\Lambda^2}4\sum_j r_j^2.
$$
The cross terms of each triple with consecutive gaps $a,b$ are twice $(u+v)w-uv$, for angles $u,v,w$ corresponding respectively to $a,b,a+b$. They are nonnegative: $f(a)=1/\arctan(c/a)$ is subadditive because $f(a)/a$ decreases (use that $\arctan z/z$ decreases). Finally $0\le 1-u\cot u\le u^2/2$ for $0<u<\pi/2$, by integrating $t\sin t$ from 0 to $u$ and bounding $\sin t$ by $\sin u$. Thus the deficit is at most $N^{-1}\sum_{j>l}\alpha_{jl}^2$, as required.

**Cross term.** For $|d|\le6$ define
$$
H(d)=\frac q c\arctan\frac{c}{q+d}-1+\frac d q .
$$
Then $|H|\le73/q^2$ and $|H'|\le64/q^2$. Replacing arctangent by its argument gives $d^2/[q(q+d)]$ with error at most $qc^2/[3(q+d)^3]$. Use $q+d\ge q/2$, $c\le\pi/q$, and for the derivative use
$$
|H'|=\frac{|2qd+d^2+c^2|}{q((q+d)^2+c^2)}.
$$
Summing the residual equations over the upper group leaves only cross pairs. Since $\sum_{\rm cross}(r_j-r_l)=N C_p/q$ with $j$ upper and $l$ lower, we obtain
$$
(1+2/q^2)C_p=C^0_p+J_p,\qquad
J_p=(2/N)\sum_{\rm cross} H(r_j-r_l).
$$
There are at most $N^2/4$ pairs, giving $|J_p|\le 36.5N/q^2$. When $p$ increases by one, fewer than $N$ pairs are added or removed altogether. Over the common pairs the sum of absolute changes in $d$ is at most $N\sum_j|\Delta r_j|\le12N$. Thus $|\Delta J_p|\le 2(73+12\cdot64)/q^2$. Using $|\Delta C^0_p|\le2$ and the one-sided interval for $S_p$ gives the two claims, since $2(73+12\cdot64)+4+\pi^2/2<1700$. In particular
$$
E_{p+1}-E_p=q^2+2-2(2p+1)/N+O(q^{-2})
$$
uniformly in the allowed indices. This is a small-$\Lambda$ estimate; at fixed nonzero $\Lambda$ the last error need not vanish.
