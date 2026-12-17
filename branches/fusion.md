# Closing the phase gap by a second scaling limit

Continue in the coordinates of necessary.md with $m=b$ odd and $B(u)$ the monic leading coefficient of $P$ in $v$. In particular $b\ge3$. The following avoids relying on the computer-assisted full classification on the centered hyperbola.

For large $T$ scale $r(Ts)$ back by $(u,v)\mapsto(T^{-1}u,Tv)$; its limit is $p(s)=(s,1/s)$. Let $M$ be the largest weight $i-j$ of a monomial $u^i v^j$ in $P$. Put $Q=\lim_{T\to\infty}T^{-M}P(Tu,T^{-1}v)$. This is a nonzero even polynomial, zero at the origin and on $uv=1$. Substitution in the original three-soliton polynomial and passage to the limit prove the same identity for $Q$ on that hyperbola. There is no division by a value that could be identically zero, because the pair sum and difference maps are dominant also on the hyperbola.

Independently take the simultaneous leading parts of $F(Ts,Tt)$ in (A). The terms of order $3b$ cancel. The coefficient of $T^{3b-1}$ is
$$
2b[st(s+t)]^b\left(\frac1{s+t}-\frac1s-\frac1t\right)
=-2b[st(s+t)]^{b-1}(s^2+st+t^2).
$$
This is nonzero. The quotient limit therefore gives
$$
A(s,t)=-Q(p(s)-p(t))/Q(p(s)+p(t))=
\left(\frac{s-t}{s+t}\right)^{b-1}\frac{s^2-st+t^2}{s^2+st+t^2}.
$$

By [Shi, arXiv:2611.04953v1, Appendix A.2, Lemma A.2](https://arxiv.org/pdf/2611.04953v1), $b-1=2$. Here is the short fusion argument to make explicit how common zeros are treated. In the rational function field divide $S_3/2$ by the product of all three generic plus-pair values of $Q$. Writing $Q_{\epsilon_1\epsilon_2\epsilon_3}$ for $Q$ of the signed sum, this gives, up to an overall sign,
$$
Q_{+++} A_{12}A_{13}A_{23}+Q_{++-}A_{12}+Q_{+-+}A_{13}+Q_{+--}A_{23}=0 .
$$
Only now set $(s_1,s_2,s_3)=(\omega t,t,z)$ where $\omega^2-\omega+1=0$. The displayed rational formula for $A$ is regular at the generic pair $(\omega t,t)$ and vanishes there. Also $p(\omega t)-p(t)=p(\omega^2t)$. The remaining two terms yield $A(\omega t,z)=A(\omega^2t,z)A(t,z)$. The orders at $z=t$ are $1=-1+(b-1)$, as claimed.

Since $b=3$ and $B$ is odd and divisible by $u^2-1$, it equals $u(u^2-1)$. Direct substitution gives
$$F(s,t)=-6s^2t^2(s+t)^2(s^2+st+t^2-3).$$
Hence (A) is precisely Shi's phase (9.14) after reversing the coordinate change. By phase.md this forces $P$ in the original coordinates to be $[(1+u^2)v+u][\alpha u+\beta v(uv+2)]$. The converse and the higher soliton identities are Proposition 9.25 of arXiv:2611.22194v1. This concerns the named cubic component only.
