# Full entropy, one period

Here is a fixed-squeezing benchmark for $a=\sinh^2(2s)=1$. In the last layer ignore every gate except the crossing gate $g$; all others are local with respect to the bipartition. Of the preceding layer only the two adjacent gates matter. Write $u,v$ for the squared moduli of the off-diagonal entries of their respective $2\times 2$ symmetric unitaries $V=gg^T$ (with fresh gates in place of $g$). These variables are independent and have the law of the square of a uniform $[0,1]$ variable.

Indeed, if the first row is $(\alpha,\beta)$, the second is a phase times $(-\bar\beta,\bar\alpha)$. Then $u=4p(1-p)\sin^2\theta$ for uniform $p=|\alpha|^2$, independent of the uniform relative phase. Its $j$th moment is
$4^j (j!)^2/(2j+1)!\,\binom{2j}j/4^j=1/(2j+1)$, determining the law on this compact interval.

Write $t=|g_{12}|^2=|g_{21}|^2$ for the crossing gate, an independent uniform. On the four active sites the cross block $B$ has two rows and columns. Its outer-to-outer entry vanishes. The two outer-to-inner entries have squared moduli $tu,tv$. The inner-to-inner entry is a sum of the two original inner diagonal entries multiplied by $g_{11}g_{21}$ and $g_{12}g_{22}$ respectively. Their relative phase is uniform conditional on $t,u,v$ by independent phase rotations of either input gate. Consequently, writing $D$ for the determinant of the active $BB^\dagger$,
$$
 T=t^2(u+v)+2t(1-t)(1-\sqrt{(1-u)(1-v)}\cos\phi),
 \qquad D=t^2uv,\quad 2S_2=\log(1+T+D).
$$
A sign change of the cosine does not affect its law.

## A rational interval

In [fixed.py](fixed.py), put $A=u+v+uv$. Expand $(T+D)^m$ by selecting $j$ factors $t^2 A$ and $n=m-j$ remaining factors. Integration in $t$ gives $2^n/[(2m+1)\binom{2m}n]$ before the binomial choice. Of the $n$ remaining factors, only even cosine powers $2l$ survive, giving $\binom{2l}l/4^l$. For the remaining integral use
$$
 E[A^j (1-u)^l(1-v)^l]
 =\sum_{r=0}^j(-1)^{j-r}\binom jr
 \left(E[(1+u)^r(1-u)^l]\right)^2.
$$
The seed with $r=0$ is $\int_0^1(1-x^2)^l\,dx$, obtained by integration by parts; for $r>0$ write $1+u=2-(1-u)$.

Since $1\le 1+T+D\le4$, $h=(3-2(T+D))/5$ has modulus at most $3/5$. Up to a constant, $-S_2=\sum_{m\ge1} h^m/(2m)$. Truncation at $M$ costs at most $\epsilon=(3/5)^{M+1}/[2(M+1)(1-3/5)]$ uniformly. The standard deviations differ by at most $\epsilon$ (centering is an orthogonal projection in $L^2$), and both are at most $3/4$ by the geometric majorant. Thus $2\epsilon$ suffices for the variance error. Order 36 and outward decimal rounding give
$$
 0.01430694793\le\operatorname{Var} S_2\le 0.01430694877
$$
at **one** period. This controls neither convergence in depth nor the fixed-squeezing asymptotics.
