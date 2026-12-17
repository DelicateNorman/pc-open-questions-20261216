# First term of the displacement

Use the notation of [the phase estimates](phase.md). We obtain
$$
 \boxed{\displaystyle
 \log(c_n/c_*)=\frac{c_*}{9(1-x_*)}\,n^{-1/3}\log n+O(n^{-1/3}).}
$$
All limits take even sizes. By (4) there, $\log(c_n/c_*)=O(n^{-1/6})$ since the derivative of $f_c(1)-f_c(x(c))$ with respect to $\log c$ at $c_*$ is $g>0$.

To see the positive displacement we use an independent lower bound on the **full** partition function, not on the connected cumulant. At $c=c_n$ put $d=\lfloor c n^{2/3}\rfloor$, and round $m=nx(c)+O(1)$ to even. Put $r=n-m$. Both sizes are proportional to $n$. By nonnegative coefficients, $M_n(z)\ge M_n(d)$. In the independent tridiagonal model of [the connected proof](connected.md), keep
$$
 P=a_1^3+a_2^3+3(a_1+a_2)b_1^2,
 \qquad Q=3\sum_{i=3}^{d-1}(a_i+a_{i+1})b_i^2.
$$
They are independent. The discarded monomials and these terms have nonnegative coefficients in the $a_i,b_i^2$; every joint monomial has nonnegative expectation by independence and symmetry. Thus $M_n(d)\ge\binom nr E[P^r]E[Q^m]$.

For $Q$ condition on the diagonal and apply Jensen to the even power. Replacing $b_i^2$ by $d-i$ gives a Gaussian of variance
$$
 18\left[(d-3)^2+\sum_{j=0}^{d-4}(2j+1)^2\right]=24d^3+O(d^2),
$$
yielding $E[Q^m]\ge(m-1)!!(24z^3)^{m/2}e^{-O(n^{1/3})}$, including the rounding cost.

For $P$ put $s=\sqrt{6r}/2$. Restrict $a_1,a_2,b_1$ to $[s,s+1]$. At the left endpoint the two-by-two matrix has eigenvalues $2s,0$, so $P\ge(6r)^{3/2}$ throughout the box. With $\nu=d-1$, the density of $b_1$ is
$2^{1-\nu/2}b^{\nu-1}e^{-b^2/2}/\Gamma(\nu/2)$ on $b>0$. The two Gaussian densities give a product at least $(4\pi)^{-1} e^{-(s+1)^2/2}$. Taking the smaller numerator power and the smaller exponential on the interval and applying Stirling gives
$$
 \log E[P^r]\ge \tfrac{3r}{2}\log(6r)-s^2+
 \tfrac d2\log(n/d)-O(d+\sqrt n+\log n)
 =\log D_r+\tfrac d6\log n-O(d).
$$

Combining the two bounds and using the same factorial calculation as (3) in the phase estimates gives
$$
 \log(M_n(z)/D_n)\ge n f_c(x(c))+\tfrac d6\log n-O(n^{2/3}).
$$
At equality of the two weights, the left side is $\log(2U_n(c))=n f_c(1)+O(n^{2/3})$. This gives one inequality.

For the reverse inequality use [the refined bound](sharp.md) on the lower side in (4) of the phase estimates. There is only one large component in the contributing lists near the interior maximum. All outside that neighborhood combined incur a fixed exponential penalty relative to that maximum, as established there. Uniformly for its size $r\ge\delta n$,
$$
 \log(C_r(z)/D_r)\le\tfrac z2\log(r/z)+O(n^{2/3})
 =\tfrac d6\log n+O(n^{2/3}).
$$
In (3) of the phase estimates this replaces the $O(n^{5/6})$ error in the unscaled logarithmic upper bound by $d\log n/6+O(n^{2/3})$: all other errors, including the sum over the lists and the small components, already fit into $O(n^{2/3})$. Hence $\log L_n(c)\le n f_c(x(c))+d\log n/6+O(n^{2/3})$.

Since $U_n(c)=L_n(c)$ here, the bounds imply
$$
 f_c(1)-f_c(x(c))=(c/6)n^{-1/3}\log n+O(n^{-1/3}).
$$
Taylor expand in $\log(c/c_*)$. The crude $O(n^{-1/6})$ displacement suffices for both the quadratic remainder and replacement of $c$ by $c_*$ on the right. Dividing by $g$ proves the claim. This does not give the constant at order $n^{-1/3}$ or locate the center to the $1/n$ scale.
