# Vertical pole condition: reduction notes

Change both original coordinates by multiplication by $i$. The new dispersion curve is $u+(1-u^2)v=0$, with $r(s)=(s,y_s)$, $y_s=s/(s^2-1)$. Throughout $P$ is a nonzero even polynomial vanishing on the curve and satisfying the three-soliton identity on triples from that curve. Write
$$P(u,v)=v^n B(u)+\cdots=u^m A(v)+u^{m-1}C(v)+\cdots,$$
$b=\deg B$. Thus $b\ge2$ as $1-u^2$ divides $B$, and $B(-u)=(-1)^n B(u)$. Set $L(x)=B(1+x)$,
$$F(s,t)=L(s+t)L(-s)L(-t)+L(-s-t)L(s)L(t).$$

Sending the third momentum to the vertical end $r(z)$, $z\to1$, gives this identity, by taking the coefficient of $y_z^{3n}$ in $S_3/2$ in the limit:
$$P(r(s)+r(t))F(s,-t)+P(r(s)-r(t))F(s,t)=0.$$
Indeed fixing the third sign positive leaves four terms, and the sign pair on the first two arguments selects their sum or difference. This is the leading-term construction in [Shi 2612.20393, (8.5) and Lemma 8.33](https://arxiv.org/pdf/2612.20393v1), without assuming the three-soliton condition on other components. The sum map is dominant since the two tangent vectors are generically independent. $F$ has a nonzero leading term in $t$: $L(s)+L(-s)$ is not zero identically, since otherwise $B$ is odd about 1 and has parity about 0, a nonconstant periodic polynomial. The same reasoning works with $-s$. Thus
$$-\frac{P(r(s)-r(t))}{P(r(s)+r(t))}=\frac{F(s,-t)}{F(s,t)}. \tag{A}$$
This is a rational identity; specialize only after cancellation. The $t\to1$ limit on the left is $-B(1-s)/B(1+s)$ (use evenness to write the numerator as $P(r(t)-r(s))$). There is no extra factor $(-1)^n$ in this last expression.

At $t=\infty$, normalize $B$ to be monic. Then $L(t)=t^b+bt^{b-1}+\cdots$ by parity. Each of $L(s+t)L(-t)$ and $L(-s-t)L(t)$ is $(-1)^b t^{2b}(1+bs/t+O(t^{-2}))$. Thus (A) has expansion $1-2bs/t+O(t^{-2})$. On the left $y_t=1/t+O(t^{-3})$, and $A(y_s)\ne0$ for generic $s$. The limit is $(-1)^{m+1}$ so $m$ is odd. Now $A$ is odd and $C$ even. Matching the linear term gives
$$m s+\frac{A'(y_s)+C(y_s)}{A(y_s)}=b s.$$
The second summand is invariant under $s\mapsto-1/s$, while $s$ is not. Consequently $b=m$, $C=-A'$. The upper right corner $u^m v^n$ occurs. In particular $n$ is odd too. The known polynomials have $m=3$, $B$ proportional to $u(1-u^2)$.

At this stage we only have necessary conditions. For example, $B=u^3(u^2-1)$ passes the $t=1$ test but yields a different rational expression (A). It is not a counterexample without a polynomial $P$ satisfying the original identity. For generic pairs the same pair-sum coordinates $(x,v)$ can arise from two parameter products: if $x=s+t,\ p=st$ then $v=x(p-1)/((1+p)^2-x^2)$, so the two products obey $(p-1)(p'-1)=4-x^2$. The next step in [fusion.md](fusion.md) avoids the fiber test altogether.
