# Verifying the three numerical caps

The [return estimate](return.md) depends only on $\gamma$, not on $c_0$ or the cutoff. Here is how both checks cover the open interval $(0,1)$ without assuming the final bounds are monotone.

For a cell $[l,r]$ use $\mu(r)$ as an upper bound on $\mu$, and $j(r)$ as a lower bound on $j$. Indeed $\sinh x\cosh x>x$ and $x\cosh x>\sinh x$ for $x>0$ by differentiation, so $x\coth x$ increases and $x/\sinh x$ decreases. Also $b(x)=x+x\coth x$ increases, with $b(0)=1$ by continuity.

Start at $u=1$. At each of six steps use a positive lower bound $k$ on
$$
 \frac{b(l)u-\log(1+b(l) f_l(u))}{u^2},\qquad
 f_l(u)=\int_0^u e^{-ls}\,ds .
$$
This works for all depths in the cell: $f_l(u)\le u$ decreases as $l$ increases, and $bu-\log(1+bf)$ is increasing in $b>0$ at fixed $0<f\le u$. Set $u$ to $\mu(r)/(k+1/2)$ or any upward rounding. By induction the trough variable is below every updated $u$. Use the sixth $k$ in the three bounds, with $\gamma\mu$ replaced by $r\mu(r)$ and $j$ by $j(r)$.

* [verify.py](verify.py) evaluates these endpoint expressions in Arb ball arithmetic on 128 cells, using $f_0(u)=u$. Each strict target must be separated from its ball. The printed floating point maxima are diagnostics only. Tighter targets test rejection by this certificate, not sharpness.
* [rational.py](rational.py) takes 200 cells. It encloses $\cosh x$ and $\sinh(x)/x$ by their even Taylor sums through degree 20 plus a one-sided error $2/22!$ (dominate by the factorial tail for $0\le x\le1$). Ratios bound $b,\mu,j$; the updated $u$ is rounded up to a multiple of $10^{-10}$. No logarithm or exponential is evaluated.

For the second calculation use $w=b_{\rm low}u(1-lu/2+(lu)^2/6)$, an upper bound for $b_{\rm low} f_l(u)$ by integrating the quadratic Taylor upper bound for $e^{-ls}$. The logarithm is increasing, and
$$
 w-\log(1+w)=w^2\int_0^1 \frac{s}{1+ws}\,ds \ge \frac{3w^2}{6+4w}
$$
by Jensen with probability density $2s$. Thus $(b_{\rm low}u-w+3w^2/(6+4w))/u^2$ is a valid lower bound for $k$ in the sense above. The script checks positivity and compares squared rational bounds against the squares of $83/1000,45/1000,60/1000$. Only the diagnostic output uses floats.
