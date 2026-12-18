# A four-factor coefficient inequality

For $\lambda_i>0$, write $a_*=\max_i\lambda_i$ and
$$
 C(z)=\prod_{i=1}^4(1-\lambda_i z)^{-1/2}=\sum C_j z^j.
$$
Then $(j+1)C_{j+1}\ge a_* j C_j$ for all $j\ge0$. One cannot simply transfer a single factor's binomial ratio through a convolution.

Scale $a_*$ to one and place it first. The last three factors are an average of $(1-rz)^{-3/2}$ with $0\le r\le1$: use $r=\sum_{i=2}^4 U_i\lambda_i$ with $(U_2,U_3,U_4)$ Dirichlet with parameters $(1/2,1/2,1/2)$. Indeed the mixed moments are $\prod_i(1/2)_{e_i}/(3/2)_{\sum_i e_i}$ by the beta integral, with rising factorials, so the power series agree. It suffices by linearity to bound the coefficients $f_j$ of
$$
 f(z)=(1-z)^{-1/2}(1-rz)^{-3/2}.
$$
Set $D_j=(j+1)f_{j+1}-j f_j$. We have $D_0>0$, $D_1=(1+15r^2)/4$. For $j\ge2$, logarithmic differentiation yields
$$
 D_j=(1/2+(j+3/2)r)f_j-(j+1)r f_{j-1}.
$$
If $r\le(j-1)/(j+3)$ then $D_{j-1}\ge0$ gives the conclusion by substitution.

Otherwise $s=(j+2)(1-r)<4(j+2)/(j+3)<4$. With $U$ beta distributed with parameters $(1/2,3/2)$ and $X=r+(1-r)U$, the same moment calculation gives $f_j=(j+1)\mathbb E X^j$. Thus
$$
 \frac{D_j}{(j+1)r^j}=
 \sum_{i=0}^j \binom ji
 \left(\frac{s}{j+2-s}\right)^i
 \frac{(1/2)_i}{(2)_i}
 \left(2-\frac{3s}{2(i+2)}\right).
$$
Indeed $D_j/(j+1)=\mathbb E[X^j(2-s(1-U))]$. Every term is nonnegative if $s\le8/3$. Otherwise only the constant term can be negative. For $i=1,2$ we may lower bound the product of the binomial and the power by $s^i/i!$: here $j+2-s\le j-2/3$ and $j(j-1)\ge(j-2/3)^2$ for $j\ge2$.

For $8/3<s\le10/3$ retaining the first three terms now gives
$$
 2-s/4-3s^3/128>0
$$
by evaluation at the right endpoint. For $10/3<s<4$ we must have $j\ge3$ (when $j=2$, $s<16/5$). Use the same estimate at $i=3$, since $j(j-1)(j-2)\ge(j-4/3)^3$ for $j\ge3$. Keeping the first four terms gives
$$
 2-s/4+s^3/384-s^4/256>0,
$$
since $s<4$. This closes the induction. Averaging and restoring the scale proves the inequality used in [the all-order test](orders.md).
