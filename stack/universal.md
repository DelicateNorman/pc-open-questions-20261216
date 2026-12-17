# Comparison for a general string

This auxiliary result explains why we ask about a **constrained** extremum. Use the notation, hypotheses and coefficient derivation in [coefficients.md](coefficients.md). We obtain
$$
 r_2\le \tfrac25 r_1^2 ,
$$
strictly for nonconstant $w$ (modulo null sets). This addresses the bound in [Lóczi–Ketcheson, Conjecture 11.14](https://arxiv.org/pdf/2612.25594v1) for the regular positive media described there. It does not decide the [layer problem](statement.md).

By (1), we need $3B+C\ge8A^2/5$. If $A=0$ then $v=0$ and $w=1$ a.e. Suppose $A>0$. Integration by parts gives $C=B+2\langle v(v')^2\rangle$. Hence the desired difference is the integral over one period of
$$
 G(v,v')=V(v)+(2v-16A/5)(v')^2,\qquad
 V(v)=4(v-A/4)^2+27A^2/20 .
$$
The integrand is positive on the critical set and wherever $v\ge h=8A/5$.

The open set $v'\ne0$ is a countable disjoint union of arcs on the circle. Orient each so $v$ increases, reversing the independent variable if necessary. The derivative in that orientation starts at zero at the lower end $m$ of the range. Integrating $2v'v''$ and using $v''=1-w<1$ a.e. gives $0<s=|v'|<\sqrt{2(v-m)}$ in the interior. At heights $y<h$ the expression
$$
 V(y)/s+(2y-16A/5)s
$$
is strictly decreasing for $s>0$. Change variables to height along the arc, first away from its endpoints and then by passage to the limit. With $M$ the smaller of $h$ and the largest height, the part below $h$, if nonempty, therefore contributes strictly more than
$$
 \int_m^M \left[\frac{V(y)}{\sqrt{2(y-m)}}+(2y-16A/5)\sqrt{2(y-m)}\right]dy
 =\int_0^T G(m+x^2/2,x)\,dx,\qquad T=\sqrt{2(M-m)} .
$$
The comparison singularity is integrable, and the original integrand is bounded in the spatial coordinate. Put $t=T^2/3$ and $b=m+t/2$. Under uniform averaging on $[0,T]$, $x^2$ has mean $t$ and variance $4t^2/5$. The right side divided by $T$ is
$$
 4b^2+2b(t-A)+\tfrac85(t-A)^2
 =4(b+(t-A)/4)^2+\tfrac{27}{20}(t-A)^2\ge0 .
$$
Summing is legitimate by absolute integrability. A nonconstant function has a nonempty moving arc, which proves strictness.

For sharpness take a narrow layer of width $\epsilon$ containing mass $1-\epsilon$ and a complementary layer containing mass $\epsilon$, both constant and positive. At fixed $\lambda$ the first transfer tends to the matrix with diagonal one, lower left $-\lambda$ and upper right zero; the other tends to free propagation with diagonal one, upper right one and lower left zero. This follows coefficientwise from the Taylor series of the layer transfer (the squared phase is $\lambda$ times length times mass). Thus $\Delta\to2-\lambda$ coefficientwise, and (2) gives $r_1\to-1/12,\ r_2\to1/360$. This sequence is for the general inequality, not for equal volumes and fixed contrast.
